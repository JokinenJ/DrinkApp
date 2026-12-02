import flet as ft
from config import GOLD, TEXT, MUTED

# ============================================================
# ABOUT VIEW
# ============================================================

class AboutView:

    def __init__(self):

        self.url_launcher = ft.UrlLauncher()

        # ============================================================
        # PAGE CONTENT
        # ============================================================

        self.content = ft.Column(
            controls=[

                ft.Container(
                    content=ft.Text(
                        "About DrinkApp",
                        size=28,
                        weight=ft.FontWeight.BOLD,
                        color=TEXT,
                        text_align=ft.TextAlign.CENTER,
                    ),
                    margin=ft.Margin(top=-10, left=0, right=0, bottom=0),
                ),

                # ============================================================
                # INFORMATION BOX
                # ============================================================

                ft.Container(
                    content=ft.Column(
                        controls=[

                            ft.Row(
                                controls=[
                                    ft.Icon(
                                        ft.Icons.LOCAL_BAR,
                                        color=MUTED,
                                        size=48,
                                    ),
                                    ft.Text(
                                        "OVERVIEW",
                                        size=16,
                                        weight=ft.FontWeight.BOLD,
                                        color=GOLD,
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                    ft.Icon(
                                        ft.Icons.LOCAL_BAR,
                                        color=MUTED,
                                        size=48,
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),

                            ft.Text(
                                "DrinkApp was created as a\n"
                                "school project to practice UI\n"
                                "and application development.\n\n"
                                "The app uses the free API provided by\n"
                                "TheCocktailDB to retrieve drink data,\n"
                                "including names, images,\n"
                                "ingredients and instructions.",
                                size=13,
                                color=TEXT,
                                text_align=ft.TextAlign.CENTER,
                            ),

                            # ============================================================
                            # SOURCES
                            # ============================================================
                            
                            ft.Column(
                                controls=[

                                    ft.Text(
                                        "SOURCES",
                                        size=16,
                                        weight=ft.FontWeight.BOLD,
                                        color=GOLD,
                                        text_align=ft.TextAlign.CENTER,
                                    ),

                                    ft.Container(
                                        content=ft.Column(
                                            controls=[
                                                ft.Text(
                                                    "TheCocktailDB",
                                                    size=14,
                                                    color=TEXT,
                                                    weight=ft.FontWeight.BOLD,
                                                    text_align=ft.TextAlign.CENTER,
                                                ),
                                                ft.Text(
                                                    "https://www.thecocktaildb.com/",
                                                    size=12,
                                                    color=MUTED,
                                                    text_align=ft.TextAlign.CENTER,
                                                ),
                                            ],
                                            spacing=0,
                                            alignment=ft.MainAxisAlignment.CENTER,
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        ),
                                        width=float("inf"),
                                        height=48,
                                        alignment=ft.Alignment.CENTER,
                                        on_click=lambda e: e.page.run_task(
                                            self.url_launcher.launch_url,
                                            "https://www.thecocktaildb.com/",
                                        ),
                                    ),

                                    ft.Container(
                                        content=ft.Column(
                                            controls=[
                                                ft.Text(
                                                    "Cocktail API Documentation",
                                                    size=14,
                                                    color=TEXT,
                                                    weight=ft.FontWeight.BOLD,
                                                    text_align=ft.TextAlign.CENTER,
                                                ),
                                                ft.Text(
                                                    "https://www.thecocktaildb.com/documentation",
                                                    size=12,
                                                    color=MUTED,
                                                    text_align=ft.TextAlign.CENTER,
                                                ),
                                            ],
                                            spacing=0,
                                            alignment=ft.MainAxisAlignment.CENTER,
                                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        ),
                                        width=float("inf"),
                                        height=48,
                                        alignment=ft.Alignment.CENTER,
                                        on_click=lambda e: e.page.run_task(
                                            self.url_launcher.launch_url,
                                            "https://www.thecocktaildb.com/documentation",
                                        ),
                                    ),

                                ],
                                spacing=4,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),

                        ],
                        spacing=12,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    bgcolor="#CC242424",
                    border=ft.Border.all(1, "#38342D"),
                    border_radius=10,
                    padding=16,
                    width=float("inf"),
                    margin=ft.Margin(top=64, left=0, right=0, bottom=0),
                ),

            ],
            spacing=16,
            width=float("inf"),
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        )
