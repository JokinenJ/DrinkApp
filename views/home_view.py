import flet as ft
from datetime import date

from config import GOLD, TEXT, MUTED

# --------------------------------------------------------
# HOME VIEW
# --------------------------------------------------------

class HomeView:

    def __init__(self):

        self.random_message = ft.Text(
            "",
            size=20,
            color=TEXT,
            text_align=ft.TextAlign.CENTER,
            visible=False,
            margin=10,
        )

        self.pick_date = ft.Text(
            "",
            size=15,
            color=MUTED,
            text_align=ft.TextAlign.CENTER,
        )

        self.pick_name = ft.Text(
            "Loading today's pick...",
            size=22,
            weight=ft.FontWeight.BOLD,
            color=TEXT,
            text_align=ft.TextAlign.CENTER,
        )

        self.pick_alcoholic = ft.Text(
            "",
            size=12,
            color=GOLD,
        )

        self.pick_category = ft.Text(
            "",
            size=12,
            color=GOLD,
        )

        self.pick_glass = ft.Text(
            "",
            size=12,
            color=GOLD,
        )

        self.pick_image = ft.Container(
            width=116,
            height=116,
            border=ft.Border.all(1, GOLD),
            border_radius=10,
            alignment=ft.Alignment.CENTER,
        )

        self.view_recipe_button = ft.Button(
            content=ft.Row(
                controls=[
                    ft.Text(
                        "View Recipe",
                        size=17,
                        color=TEXT,
                        margin=ft.Margin(left=4)
                    ),
                    ft.Icon(
                        ft.Icons.CHEVRON_RIGHT,
                        color=GOLD,
                        size=30,
                        margin=ft.Margin(top=1)
                    ),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=0,
            ),
            on_click=self._open_todays_pick,
            width=float("inf"),
            style=ft.ButtonStyle(
                mouse_cursor=ft.MouseCursor.CLICK,
                bgcolor="#242424",
                side=ft.BorderSide(1, "#38342D"),
                shape=ft.RoundedRectangleBorder(
                    radius=8,
                ),
                padding=ft.Padding.only(
                    left=35,
                    right=18,
                    top=18,
                    bottom=18,
                ),
            ),
            margin=ft.Margin(0, 8, 0, 2),
        )

        self.on_view_recipe = None

        # ------------------------------------------------------------
        # PAGE CONTENT
        # ------------------------------------------------------------

        self.content = ft.Column(
            controls=[

                ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Container(
                                content=ft.Image(
                                    src="drinkapp_logo.png",
                                    width=360,
                                    height=120,
                                    fit=ft.BoxFit.CONTAIN,
                                    semantics_label="DrinkApp",
                                ),
                                alignment=ft.Alignment.CENTER,
                                padding=ft.Padding.only(bottom=1),
                            ),
                            ft.Container(
                                height=1,
                                bgcolor=MUTED,
                            ),
                        ],
                        spacing=0,
                    ),
                    margin=ft.Margin(
                        left=-20,
                        right=-20,
                        top=-16,
                        bottom=0,
                    ),
                    width=float("inf"),
                ),

                ft.Text(
                    "What are we drinking today?",
                    size=21,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT,
                    text_align=ft.TextAlign.CENTER,
                    margin=4,
                ),

                ft.Container(
                    content=ft.Column(
                        controls=[

                            ft.Column(
                                controls=[
                                    ft.Text(
                                        "Today's Pick",
                                        size=17,
                                        weight=ft.FontWeight.BOLD,
                                        color=GOLD,
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                    self.pick_date,
                                ],
                                spacing=2,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),

                            ft.Divider(
                                color=GOLD,
                                thickness=1,
                                height=6,
                            ),

                            ft.Column(
                                controls=[
                                    self.pick_name,

                                    ft.Row(
                                        controls=[
                                            self.pick_alcoholic,
                                            ft.Container(
                                                width=4,
                                                height=4,
                                                bgcolor=GOLD,
                                                border_radius=50,
                                            ),
                                            self.pick_category,
                                            ft.Container(
                                                width=4,
                                                height=4,
                                                bgcolor=GOLD,
                                                border_radius=50,
                                            ),
                                            self.pick_glass,
                                        ],
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        spacing=6,
                                        wrap=True,
                                    ),
                                ],
                                spacing=2,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),

                            ft.Row(
                                controls=[
                                    ft.Icon(
                                        ft.Icons.LOCAL_BAR,
                                        color=MUTED,
                                        size=52,
                                    ),
                                    self.pick_image,
                                    ft.Icon(
                                        ft.Icons.LOCAL_BAR,
                                        color=MUTED,
                                        size=52,
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_EVENLY,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                margin=ft.Margin(top=4),
                            ),

                            self.view_recipe_button,
                        ],
                        spacing=8,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                    ),
                    bgcolor="#CC141414",
                    border=ft.Border.all(1, "#38342D"),
                    border_radius=10,
                    padding=ft.Padding.symmetric(horizontal=16, vertical=12),
                    width=float("inf"),
                ),

                self.random_message,
            ],
            spacing=10,
            width=float("inf"),
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        )

    # --------------------------------------------------------
    # HUPDATES AND ACTIONS
    # --------------------------------------------------------

    def set_random_message(self, message):
        self.random_message.value = message
        self.random_message.visible = bool(message)

    def set_todays_pick(self, drink, pick_date=None):

        if pick_date:
            parsed_date = date.fromisoformat(pick_date)

            self.pick_date.value = (
                f"{parsed_date.day}."
                f"{parsed_date.month}."
                f"{parsed_date.year}"
            )
        else:
            self.pick_date.value = ""

        if not drink:

            self.pick_name.value = "Today's Pick unavailable"
            self.pick_alcoholic.value = ""
            self.pick_category.value = ""
            self.pick_glass.value = ""
            self.pick_image.content = None
            self.pick_date.value = ""

            return

        self.pick_name.value = drink.get(
            "strDrink", ""
        )

        self.pick_alcoholic.value = drink.get(
            "strAlcoholic", ""
        )

        self.pick_category.value = drink.get(
            "strCategory", ""
        )

        self.pick_glass.value = drink.get(
            "strGlass", ""
        )

        image_url = drink.get("strDrinkThumb")

        self.pick_image.content = (
            ft.Image(
                src=image_url,
                width=116,
                height=116,
                fit=ft.BoxFit.COVER,
                border_radius=10,
            )
            if image_url
            else None
        )

    async def _open_todays_pick(self, e):

        if self.on_view_recipe:
            await self.on_view_recipe(e)