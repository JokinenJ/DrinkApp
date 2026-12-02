import flet as ft
from config import GOLD, MUTED, TEXT, SURFACE

# ============================================================
# FAVORITES VIEW
# ============================================================

class FavoritesView:

    def __init__(
        self,
        favorites,
        on_open_drink,
    ):

        self.favorites = favorites
        self.on_open_drink = on_open_drink

        self.content = self.build()

    def build(self):

        # ============================================================
        # FAVORITES LIST
        # ============================================================

        fav_list_column = ft.Column(
            spacing=8,
            width=float("inf"),
            margin=6
        )

        if not self.favorites:

            fav_list_column.controls.append(
                ft.Container(
                    content=ft.Text(
                        "You haven't saved any favorite drinks yet.\n"
                        "Open a drink and tap 'Add to Favorites'!",
                        size=14,
                        color=MUTED,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    alignment=ft.Alignment.CENTER,
                    padding=30,
                )
            )

        else:

            for fav_drink in self.favorites.values():

                async def open_fav(e, selected=fav_drink):
                    await self.on_open_drink(
                        selected,
                        from_view="favorites",
                    )

                fav_list_column.controls.append(
                    ft.Button(
                        content=ft.Row(
                            controls=[
                                ft.Icon(
                                    ft.Icons.FAVORITE,
                                    color=GOLD,
                                ),
                                ft.Text(
                                    fav_drink.get(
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
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        on_click=open_fav,
                        width=float("inf"),
                        height=48,
                        style=ft.ButtonStyle(
                            bgcolor=SURFACE,
                            mouse_cursor=ft.MouseCursor.CLICK,
                            shape=ft.RoundedRectangleBorder(
                                radius=10,
                            ),
                        ),
                    )
                )

        # --------------------------------------------------------
        # PAGE CONTENT
        # --------------------------------------------------------

        return ft.Column(
            controls=[
                ft.Text(
                    "My Favorite Drinks",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                    color=TEXT,
                    text_align=ft.TextAlign.CENTER,
                ),

                fav_list_column,
            ],
            spacing=14,
            width=float("inf"),
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        )

    def update_favorites(self, favorites):
        self.favorites = favorites
        self.content = self.build()
