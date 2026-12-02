import flet as ft
from pathlib import Path

from storage.favorites import load_favorites

from views.home_view import HomeView
from views.search_view import SearchView
from views.details_view import DetailsView
from views.favorites_view import FavoritesView
from views.about_view import AboutView
from views.top_bar import TopBar
from views.navigation_bar import NavigationBar
from views.layout import AppLayout

from controllers.navigation import NavigationController
from controllers.drink_controller import DrinkController

from config import BG

# ============================================================
# APPLICATION ENTRY POINT
# ============================================================

def main(page: ft.Page):

    # ============================================================
    # PAGE SETTINGS
    # ============================================================

    page.title = "DrinkApp"
    page.window.width = 360
    page.window.height = 800
    page.window.resizable = False
    page.bgcolor = BG
    page.padding = 0
    page.scroll = None
    page.theme_mode = ft.ThemeMode.DARK

    icon_path = Path(__file__).resolve().parent / "assets" / "app_icon.ico"
    page.window.icon = str(icon_path)

    page.fonts = {
        "Inter": "fonts/Inter_24pt-Bold.ttf",
    }

    page.theme = ft.Theme(
        font_family="Inter",
    )

    # ============================================================
    # APPLICATION DATA
    # ============================================================

    favorites = load_favorites()

    # ============================================================
    # CALLBACKS
    # ============================================================

    def show_home(e=None):

        drink_controller.cancel_pending_requests()
        navigation.show_home()

    def show_search(e=None):

        drink_controller.cancel_pending_requests()
        navigation.show_search()

    def show_favorites(e=None):

        drink_controller.cancel_pending_requests()
        navigation.show_favorites()

    async def search_drinks(e):

        await drink_controller.search_drinks(e)

    async def filter_drinks(selected_filter):

        await drink_controller.filter_drinks(
            selected_filter
        )

    async def random_drink(e=None):

        await drink_controller.random_drink(e)

    async def open_drink(drink, from_view="home"):

        await drink_controller.open_drink(
            drink,
            from_view=from_view,
        )

    # ============================================================
    # NAVIGATION BAR
    # ============================================================

    navigation_bar = NavigationBar(
        on_home=show_home,
        on_surprise=random_drink,
        on_search=show_search,
        on_favorites=show_favorites,
    )

    # ============================================================
    # TOP BAR
    # ============================================================

    top_bar = TopBar(
        on_back=lambda e: navigation.go_back(e),
        on_forward=lambda e: navigation.go_forward(e),
        on_about=lambda e: navigation.show_about(e),
    )

    # ============================================================
    # APPLICATION LAYOUT
    # ============================================================

    layout = AppLayout(
        page=page,
        top_bar=top_bar,
        navigation_bar=navigation_bar,
    )

    # ============================================================
    # VIEW INITIALIZATION
    # ============================================================

    details_view = DetailsView()

    home_view = HomeView()

    about_view = AboutView()

    search_view = SearchView(
        on_search=search_drinks,
        on_filter_change=filter_drinks,
        on_open_drink=open_drink,
    )

    favorites_view = FavoritesView(
        favorites=favorites,
        on_open_drink=open_drink,
    )

    # ============================================================
    # CONTROLLER INITIALIZATION
    # ============================================================

    navigation = NavigationController(
        page=page,
        layout=layout,
        home_view=home_view,
        search_view=search_view,
        details_view=details_view,
        favorites_view=favorites_view,
        about_view=about_view,
        favorites=favorites,
    )

    drink_controller = DrinkController(
        page=page,
        home_view=home_view,
        search_view=search_view,
        details_view=details_view,
        navigation=navigation,
        favorites=favorites,
    )

    # ============================================================
    # TODAY'S PICK CALLBACK
    # ============================================================

    home_view.on_view_recipe = (
        drink_controller.open_todays_pick
    )

    # ============================================================
    # START APPLICATION
    # ============================================================

    navigation.show_home()

    page.run_task(
        drink_controller.load_daily_pick
    )
