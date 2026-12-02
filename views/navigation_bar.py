import flet as ft
from config import BG, GOLD, TEXT

# --------------------------------------------------------
# NAVIGATION BAR
# --------------------------------------------------------

class NavigationBar:

    def __init__(
        self,
        on_home,
        on_surprise,
        on_search,
        on_favorites,
    ):

        self.active_item = "home"
        self.items = {}
        self.is_spinning = False
        self.rotation = 0

        self.surprise_on_click = on_surprise

        # --------------------------------------------------------
        # NAVIGATION BUTTONS
        # --------------------------------------------------------

        self.home_button = self._create_item(
            name="home",
            label="Home",
            icon=ft.Icons.HOME,
            on_click=on_home,
        )

        self.surprise_button = self._create_item(
            name="surprise",
            label="Surprise Me",
            icon=ft.Icons.CASINO,
            on_click=self._on_surprise_click,
        )

        self.search_button = self._create_item(
            name="search",
            label="Search",
            icon=ft.Icons.SEARCH,
            on_click=on_search,
        )

        self.favorites_button = self._create_item(
            name="favorites",
            label="Favorites",
            icon=ft.Icons.FAVORITE,
            on_click=on_favorites,
        )

        self.dice_icon = self.items["surprise"]["icon"]

        self.content = ft.Row(
            controls=[
                self.home_button,
                self.surprise_button,
                self.search_button,
                self.favorites_button,
            ],
            spacing=0,
            width=float("inf"),
            height=90,
        )

    # ------------------------------------------------------------
    # NAVIGATION ITEM CREATION
    # ------------------------------------------------------------

    def _create_item(self, name, label, icon, on_click):

        icon_control = ft.Icon(
            icon,
            size=48,
            color=BG,
            rotate=0,
            animate_rotation=ft.Animation(
                1500,
                ft.AnimationCurve.LINEAR,
            ),
            on_animation_end=(
                self._on_dice_animation_end
                if name == "surprise"
                else None
            ),
        )

        text_control = ft.Text(
            label,
            size=12,
            weight=ft.FontWeight.BOLD,
            color=BG,
            text_align=ft.TextAlign.CENTER,
        )

        button = ft.Container(
            content=ft.Column(
                controls=[icon_control, text_control],
                spacing=2,
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            expand=1,
            height=90,
            bgcolor=GOLD,
            border=(
                ft.Border(
                    right=ft.BorderSide(1, "#806B4F"),
                )
                if name != "favorites"
                else None
            ),
            alignment=ft.Alignment.CENTER,
            padding=0,
            on_click=on_click,
        )

        self.items[name] = {
            "container": button,
            "icon": icon_control,
            "text": text_control,
        }

        return button

    # ------------------------------------------------------------
    # SURPRISE ME BUTTON & ANIMATION
    # ------------------------------------------------------------

    async def _on_surprise_click(self, e):

        if self.is_spinning:
            return

        await self.surprise_on_click(e)

    def start_surprise_loading(self):

        if self.is_spinning:
            return

        self.is_spinning = True
        self._start_dice_rotation()

    def _start_dice_rotation(self):

        if not self.is_spinning:
            return

        self.rotation += 2 * 3.141592653589793

        self.dice_icon.rotate = self.rotation
        self.dice_icon.update()

    def _on_dice_animation_end(self, e):

        if e.data == "rotation" and self.is_spinning:
            self._start_dice_rotation()

    def stop_surprise_loading(self):

        self.is_spinning = False
        self.rotation = 0

        self.dice_icon = ft.Icon(
            ft.Icons.CASINO,
            size=48,
            color=(
                TEXT
                if self.active_item == "surprise"
                else BG
            ),
            rotate=0,
            animate_rotation=ft.Animation(
                1500,
                ft.AnimationCurve.LINEAR,
            ),
            on_animation_end=self._on_dice_animation_end,
        )

        self.items["surprise"]["container"].content.controls[0] = (
            self.dice_icon
        )
        self.items["surprise"]["icon"] = self.dice_icon
        self.items["surprise"]["container"].update()

    # ------------------------------------------------------------
    # UPDATE ACTIVE NAVIGATION ITEM
    # ------------------------------------------------------------

    def set_active(self, name):

        self.active_item = name

        for item_name, controls in self.items.items():

            is_active = item_name == name

            controls["container"].bgcolor = (
                "#A47A3E" if is_active else GOLD
            )

            controls["icon"].color = (
                TEXT if is_active else BG
            )

            controls["text"].color = (
                TEXT if is_active else BG
            )
