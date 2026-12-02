import flet as ft
from config import BG, SURFACE, GOLD, TEXT, MUTED

# --------------------------------------------------------
# SEARCH VIEW
# --------------------------------------------------------

class SearchView:

    def __init__(
        self,
        on_search,
        on_filter_change,
        on_open_drink,
    ):

        self.on_open_drink = on_open_drink
        self.on_filter_change = on_filter_change

        self.selected_filter = "All"

        self.search_loader = ft.ProgressRing(
            width=20,
            height=20,
            stroke_width=1,
            color=GOLD,
            visible=False,
        )

        self.search_message = ft.Text(
            "",
            size=16,
            color=TEXT,
            text_align=ft.TextAlign.CENTER,
            margin=4,
        )

        self.suggestions = ft.Column(
            spacing=6,
            width=float("inf"),
        )

        self.search_field = ft.TextField(
            label="Drink name",
            prefix_icon=ft.Icons.SEARCH,
            suffix=ft.Container(
                content=self.search_loader,
                width=18,
                height=18,
                alignment=ft.Alignment.CENTER,
            ),
            width=float("inf"),
            bgcolor=SURFACE,
            color=TEXT,
            label_style=ft.TextStyle(color=MUTED),
            border={
                ft.ControlState.DEFAULT: ft.OutlineInputBorder(
                    border_radius=12,
                    side=ft.BorderSide(color="#494238"),
                ),
                ft.ControlState.FOCUSED: ft.OutlineInputBorder(
                    border_radius=12,
                    side=ft.BorderSide(color=GOLD),
                ),
            },
            on_change=on_search,
        )

        # --------------------------------------------------------
        # SEARCH FILTERS
        # --------------------------------------------------------

        self.filter_buttons = {}

        filter_options = [
            ("All", "All"),
            ("Alcoholic", "Alcoholic"),
            ("Non-Alcoholic", "Non_Alcoholic"),
        ]

        for label, value in filter_options:

            async def select_filter(e, selected=value):
                if self.selected_filter == selected:
                    return

                self.selected_filter = selected
                self.update_filter_buttons()

                await self.on_filter_change(selected)

            button = ft.Button(
                content=ft.Text(
                    label,
                    size=10 if value == "Non_Alcoholic" else 11,
                    color=BG if value == "All" else TEXT,
                    text_align=ft.TextAlign.CENTER,
                ),
                on_click=select_filter,
                expand=True,
                style=ft.ButtonStyle(
                    mouse_cursor=ft.MouseCursor.CLICK,
                    bgcolor=GOLD if value == "All" else SURFACE,
                    shape=ft.RoundedRectangleBorder(
                        radius=10,
                    ),
                ),
            )

            self.filter_buttons[value] = button

        self.filter_section = ft.Column(
            controls=[
                ft.Text(
                    "Drink type",
                    size=13,
                    weight=ft.FontWeight.W_500,
                    color=TEXT,
                ),
                ft.Row(
                    controls=list(self.filter_buttons.values()),
                    spacing=5,
                ),
            ],
            spacing=8,
        )

        self.bottom_spacer = ft.Container(
            height=300,
            visible=False,
        )

        # --------------------------------------------------------
        # PAGE CONTENT
        # --------------------------------------------------------        

        self.content = ft.Column(
            controls=[

                ft.Text(
                    "Search",
                    size=26,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT,
                    text_align=ft.TextAlign.CENTER,
                ),

                ft.Container(height=4),

                self.search_field,
                self.filter_section,
                self.search_message,
                self.suggestions,
                self.bottom_spacer,
            ],
            spacing=12,
            width=float("inf"),
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        )

    # -------------------------
    # UPDATES & RESULTS
    # -------------------------

    def update_filter_buttons(self):

        for value, button in self.filter_buttons.items():

            selected = value == self.selected_filter

            button.content = ft.Text(
                "Non-Alcoholic" if value == "Non_Alcoholic" else value,
                size=10 if value == "Non_Alcoholic" else 11,
                color=BG if selected else TEXT,
                text_align=ft.TextAlign.CENTER,
            )

            button.style = ft.ButtonStyle(
                mouse_cursor=ft.MouseCursor.CLICK,
                bgcolor=GOLD if selected else SURFACE,
                shape=ft.RoundedRectangleBorder(
                    radius=10,
                ),
            )

    def clear_search(self):
        self.suggestions.controls.clear()
        self.search_message.value = ""
        self.bottom_spacer.visible = False

    def set_search_loading(self, loading):
        self.search_loader.visible = loading

    def set_search_message(self, message):
        self.search_message.value = message

    def show_search_results(self, drinks):

        self.suggestions.controls.clear()
        self.bottom_spacer.visible = bool(drinks)

        for drink in drinks:

            async def select_drink(e, selected=drink):
                await self.on_open_drink(
                    selected,
                    from_view="search",
                )

            self.suggestions.controls.append(
                ft.Button(
                    content=ft.Row(
                        controls=[
                            ft.Icon(
                                ft.Icons.LOCAL_BAR,
                                color=GOLD,
                            ),
                            ft.Text(
                                drink.get(
                                    "strDrink",
                                    "Unnamed Drink",
                                ),
                                color=TEXT,
                                expand=True,
                            ),
                            ft.Icon(
                                ft.Icons.CHEVRON_RIGHT,
                                color=MUTED,
                            ),
                        ],
                        spacing=10,
                    ),
                    on_click=select_drink,
                    width=float("inf"),
                    style=ft.ButtonStyle(
                        bgcolor=SURFACE,
                        mouse_cursor=ft.MouseCursor.CLICK,
                        shape=ft.RoundedRectangleBorder(
                            radius=10,
                        ),
                    ),
                )
            )
