# ============================================================
# NAVIGATION CONTROLLER
# ============================================================

class NavigationController:

    def __init__(
        self,
        page,
        layout,
        home_view,
        search_view,
        details_view,
        favorites_view,
        about_view,
        favorites,
    ):

        self.page = page
        self.layout = layout

        self.home_view = home_view
        self.search_view = search_view
        self.details_view = details_view
        self.favorites_view = favorites_view
        self.about_view = about_view

        self.favorites = favorites

        self.current_view = "home"
        self.previous_view = "home"

        self.navigation_stack = [
            {"view": "home"}
        ]
        self.forward_stack = []

        self.details_content = None

    # ============================================================
    # NAVIGATION HISTORY
    # ============================================================

    MAX_HISTORY = 30

    def _add_history_entry(self, entry):

        self.navigation_stack.append(entry)

        if len(self.navigation_stack) > self.MAX_HISTORY:
            self.navigation_stack.pop(1)

    def _update_navigation_buttons(self):

        self.layout.top_bar.set_navigation_state(
            can_go_back=len(self.navigation_stack) > 1,
            can_go_forward=bool(self.forward_stack),
    )

    def _navigate_to(self, view_name):

        if self.current_view != view_name:

            self.forward_stack.clear()

            self._add_history_entry({
                "view": view_name,
            })

        self.current_view = view_name

    def go_back(self, e=None):

        if len(self.navigation_stack) <= 1:
            return

        current_entry = self.navigation_stack.pop()

        self.forward_stack.append(current_entry)

        previous_entry = self.navigation_stack[-1]

        self._show_entry(previous_entry)

    
    def go_forward(self, e=None):

        if not self.forward_stack:
            return

        next_entry = self.forward_stack.pop()

        self._add_history_entry(next_entry)

        self._show_entry(next_entry)

    # ============================================================
    # DISPLAY VIEW
    # ============================================================

    def _show_entry(self, entry):

        view_name = entry["view"]

        self.current_view = view_name

        self.layout.top_bar.set_about_visible(
            view_name != "about"
        )

        if view_name == "home":

            self.layout.set_content(
                self.home_view.content,
                "home",
            )

            self.layout.navigation_bar.set_active("home")

        elif view_name == "search":

            self.layout.set_content(
                self.search_view.content,
                "search",
            )

            self.layout.navigation_bar.set_active("search")

        elif view_name == "favorites":

            self.favorites_view.update_favorites(
                self.favorites
            )

            self.layout.set_content(
                self.favorites_view.content,
                "favorites",
            )

            self.layout.navigation_bar.set_active("favorites")

        elif view_name == "about":

            self.layout.set_content(
                self.about_view.content,
                "about"
            )

            self.layout.navigation_bar.set_active(None)

        elif view_name == "details":

            restore = entry.get("on_restore")

            if restore:
                restore(entry["drink_data"])

            self.layout.set_content(
                self.details_content,
                "details",
            )

            self.layout.navigation_bar.set_active(None)

        self._update_navigation_buttons()
        self.page.update()

    # ============================================================
    # HOME
    # ============================================================

    def show_home(self, e=None):

        self._navigate_to("home")
        self._show_entry(self.navigation_stack[-1])

    # ============================================================
    # SEARCH
    # ============================================================

    def show_search(self, e=None):

        self._navigate_to("search")
        self._show_entry(self.navigation_stack[-1])

    # ============================================================
    # FAVORITES
    # ============================================================

    def show_favorites(self, e=None):

        self._navigate_to("favorites")
        self._show_entry(self.navigation_stack[-1])

    # ============================================================
    # DETAILS
    # ============================================================

    def show_details(
        self,
        from_view,
        on_toggle_favorite,
        on_random,
        drink_data=None,
        on_restore=None,
    ):

        self.previous_view = from_view

        self.current_view = "details"

        self.forward_stack.clear()

        self._add_history_entry({
            "view": "details",
            "drink_data": dict(drink_data or {}),
            "on_restore": on_restore,
        })

        self.details_content = self.details_view.build(
            on_toggle_favorite=on_toggle_favorite,
        )

        self.layout.top_bar.set_about_visible(True)

        self.layout.navigation_bar.set_active(None)

        self.layout.set_content(
            self.details_content,
            "details"
        )

        self._update_navigation_buttons()
        self.page.update()

        return self.navigation_stack[-1]

    # ============================================================
    # ABOUT
    # ============================================================

    def show_about(self, e=None):

        self._navigate_to("about")
        self._show_entry(self.navigation_stack[-1])
