import asyncio
import httpx

from datetime import date

from services.cocktail_api import get_drinks, search_cocktails
from storage.favorites import save_favorites
from storage.todays_pick import (
    load_todays_pick,
    save_todays_pick,
)

# Search debounce delay
DEBOUNCE_SECONDS = 0.3

# ============================================================
# DRINK CONTROLLER
# ============================================================

class DrinkController:

    def __init__(
        self,
        page,
        home_view,
        search_view,
        details_view,
        navigation,
        favorites,
    ):

        self.page = page

        self.home_view = home_view
        self.search_view = search_view
        self.details_view = details_view

        self.navigation = navigation
        self.favorites = favorites

        self.search_version = 0
        self.random_version = 0

        self.current_drink_id = ""
        self.current_drink_data = {}

        self.todays_pick = None

    # ============================================================
    # TODAY'S PICK
    # ============================================================

    async def load_daily_pick(self):

        today = date.today().isoformat()

        saved_pick = load_todays_pick()

        if (
            saved_pick
            and saved_pick.get("date") == today
            and saved_pick.get("drink")
        ):

            self.todays_pick = saved_pick["drink"]

            self.home_view.set_todays_pick(
                self.todays_pick,
                saved_pick["date"],
            )

            self.page.update()
            return

        try:

            data = await get_drinks("random.php")

            drinks = data.get("drinks") or []

            if not drinks:
                raise ValueError("No random drink returned.")

            self.todays_pick = drinks[0]

            save_todays_pick(
                self.todays_pick,
                today,
            )

            self.home_view.set_todays_pick(
                self.todays_pick,
                today,
            )

        except Exception as error:

            print(
                f"Today's Pick error: "
                f"{type(error).__name__}: {error}"
            )

            if saved_pick and saved_pick.get("drink"):

                self.todays_pick = saved_pick["drink"]

                self.home_view.set_todays_pick(
                    self.todays_pick,
                    saved_pick["date"],
                )

            else:

                self.home_view.set_todays_pick(None)

        self.page.update()

    async def open_todays_pick(self, e=None):

        if not self.todays_pick:
            return

        await self.open_drink(
            self.todays_pick,
            from_view="home",
        )

    # ============================================================
    # CANCEL PENDING REQUESTS
    # ============================================================

    def cancel_pending_requests(self):

        self.search_version += 1
        self.random_version += 1

        self.search_view.set_search_loading(False)

        self.navigation.layout.navigation_bar.stop_surprise_loading()

    # ============================================================
    # SEARCH DRINKS
    # ============================================================

    async def search_drinks(self, e=None):

        await self._perform_search()

    async def filter_drinks(self, selected_filter):

        await self._perform_search()

    async def _perform_search(self):

        self.search_version += 1
        current_search = self.search_version

        self.random_version += 1

        self.home_view.set_random_message("")

        query = (
            self.search_view.search_field.value or ""
        ).strip()

        drink_type = self.search_view.selected_filter

        self.search_view.clear_search()

        if not query:

            self.search_view.set_search_loading(False)
            self.page.update()
            return

        if len(query) == 1 and not (
            query.isascii() and query.isalpha()
        ):

            self.search_view.set_search_loading(False)
            self.page.update()
            return

        self.search_view.set_search_loading(True)

        self.page.update()

        try:

            await asyncio.sleep(DEBOUNCE_SECONDS)

            if (
                current_search != self.search_version
                or self.navigation.current_view != "search"
            ):
                return

            unique_drinks = await search_cocktails(
                query,
                drink_type=drink_type,
            )

            if (
                current_search != self.search_version
                or self.navigation.current_view != "search"
            ):
                return

            self.search_view.show_search_results(
                unique_drinks
            )

            if not unique_drinks:

                self.search_view.set_search_message(
                    "No results found."
                )

        except httpx.HTTPError as error:

            if (
                current_search == self.search_version
                and self.navigation.current_view == "search"
            ):

                print(f"Search request error: {error}")

                self.search_view.set_search_message(
                    "Search failed. Please try again."
                )

        except Exception as error:

            if (
                current_search == self.search_version
                and self.navigation.current_view == "search"
            ):

                print(
                    f"Search processing error: "
                    f"{type(error).__name__}: {error}"
                )

                self.search_view.set_search_message(
                    "An error occurred. Please try again."
                )

        finally:

            if (
                current_search == self.search_version
                and self.navigation.current_view == "search"
            ):

                self.search_view.set_search_loading(False)
                self.page.update()


    # ============================================================
    # RANDOM DRINK
    # ============================================================

    async def random_drink(self, e):

        self.search_version += 1
        self.random_version += 1

        current_random = self.random_version

        self.home_view.set_random_message("")

        navigation_bar = self.navigation.layout.navigation_bar

        navigation_bar.start_surprise_loading()

        self.page.update()

        await asyncio.sleep(0.05)

        try:

            data = await get_drinks("random.php")

            if current_random != self.random_version:
                return

            drinks = data.get("drinks") or []

            if drinks:

                await self.open_drink(
                    drinks[0],
                    from_view=self.navigation.previous_view,
                )

            else:

                self.navigation.layout.show_notification(
                    "No random drink found."
                )

        except httpx.HTTPError as error:

            if current_random == self.random_version:

                print(f"Random search error: {error}")

                self.navigation.layout.show_notification(
                    "Failed to roll a drink. Try again."
                )

        except Exception as error:

            if current_random == self.random_version:

                print(
                    f"Random processing error: "
                    f"{type(error).__name__}: {error}"
                )

                self.navigation.layout.show_notification(
                    "Failed to roll a drink. Try again."
                )

        finally:

            if current_random == self.random_version:

                self.navigation.layout.navigation_bar.stop_surprise_loading()

                if self.navigation.current_view == "home":
                    self.page.update()


    # ============================================================
    # RESTORE DRINK FROM HISTORY
    # ============================================================

    def restore_drink(self, drink):

        self.random_version += 1

        self.current_drink_id = str(
            drink.get("idDrink", "")
        )

        self.current_drink_data = dict(drink)

        self.details_view.prepare_for_drink(drink)

        if "strInstructions" in drink:
            self.details_view.populate_drink_data(drink)

        self.details_view.update_favorite_button(
            self.current_drink_id in self.favorites
        )

    # ============================================================
    # OPEN DRINK
    # ============================================================

    async def open_drink(self, drink, from_view="home"):

        self.search_version += 1
        self.random_version += 1

        current_request = self.random_version

        self.search_view.set_search_loading(False)

        self.current_drink_id = str(
            drink.get("idDrink", "")
        )

        self.current_drink_data = dict(drink)

        

        self.navigation.show_details(
            from_view=from_view,
            on_toggle_favorite=self.toggle_favorite,
            on_random=self.random_drink,
            drink_data=self.current_drink_data,
            on_restore=self.restore_drink,
        )

        self.details_view.prepare_for_drink(drink)

        history_entry = self.navigation.navigation_stack[-1]

        self.navigation.layout.navigation_bar.stop_surprise_loading()

        self.details_view.update_favorite_button(
            self.current_drink_id in self.favorites
        )

        if "strInstructions" in drink:

            self.details_view.populate_drink_data(drink)
            self.page.update()
            return

        try:

            data = await get_drinks(
                "lookup.php",
                {"i": self.current_drink_id},
            )

            drinks = data.get("drinks") or []

            if not drinks:
                self.details_view.set_status(
                    "Could not find recipe details for this drink."
                )
                self.page.update()
                return

            full_drink_data = dict(drinks[0])

            history_entry["drink_data"] = full_drink_data

            if (
                current_request == self.random_version
                and self.navigation.current_view == "details"
                and self.current_drink_id == str(
                    full_drink_data.get("idDrink", "")
                )
            ):

                self.current_drink_data = full_drink_data

                self.details_view.populate_drink_data(
                    full_drink_data
                )

                self.page.update()

        except httpx.HTTPError as error:

            if (
                current_request == self.random_version
                and self.navigation.current_view == "details"
            ):

                print(f"Error fetching drink details: {error}")

                self.details_view.set_status(
                    "Failed to load details. Please check your connection."
                )

                self.page.update()

        except Exception as error:

            if (
                current_request == self.random_version
                and self.navigation.current_view == "details"
            ):

                print(
                    f"Error processing drink details: "
                    f"{type(error).__name__}: {error}"
                )

                self.details_view.set_status(
                    "Could not process drink details."
                )

                self.page.update()

    # ============================================================
    # FAVORITES
    # ============================================================

    def toggle_favorite(self, e=None):

        if not self.current_drink_id:
            return

        if self.current_drink_id in self.favorites:

            del self.favorites[self.current_drink_id]

        else:

            self.favorites[self.current_drink_id] = {
                "idDrink": self.current_drink_id,
                "strDrink": self.current_drink_data.get(
                    "strDrink",
                    "Drink",
                ),
                "strDrinkThumb": self.current_drink_data.get(
                    "strDrinkThumb",
                    "",
                ),
            }

        save_favorites(self.favorites)

        self.details_view.update_favorite_button(
            self.current_drink_id in self.favorites
        )

        self.page.update()
