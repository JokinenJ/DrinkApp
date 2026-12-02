import flet as ft

# --------------------------------------------------------
# APPLICATION LAYOUT
# --------------------------------------------------------

class AppLayout:

    def __init__(self, page, navigation_bar, top_bar):

        self.page = page
        self.navigation_bar = navigation_bar
        self.top_bar = top_bar

        # Background images
        self.backgrounds = {
            "home": "home_bg.jpg",
            "search": "search_bg.jpg",
            "favorites": "favorites_bg.jpg",
            "details": "details_bg.jpg",
            "about": "about_bg.jpg",
        }

        # Content area
        self.content_area = ft.Container(
            expand=True,
            width=float("inf"),
        )

        # Main application layout
        self.root = ft.Column(
            controls=[
                self.top_bar.content,
                self.content_area,
                self.navigation_bar.content,
            ],
            spacing=0,
            expand=True,
            width=float("inf"),
        )

        self.page.add(
            ft.SafeArea(
                expand=True,
                avoid_intrusions_top=True,
                avoid_intrusions_bottom=True,
                avoid_intrusions_left=False,
                avoid_intrusions_right=False,
                maintain_bottom_view_padding=True,
                content=self.root,
            )
        )

    # ------------------------------------------------------------
    # SHOW NOTIFICATION
    # ------------------------------------------------------------

    def show_notification(self, message):

        notification = ft.SnackBar(
            content=ft.Text(
                message,
                color="#C49A5A",
                size=14,
            ),
            bgcolor="#242424",
            duration=2000,
            behavior=ft.SnackBarBehavior.FLOATING,
            margin=ft.Margin.only(bottom=100),
        )

        self.page.show_dialog(notification)

    # ------------------------------------------------------------
    # UPDATE CONTENT AREA
    # ------------------------------------------------------------

    def set_content(self, content, view_name="home"):

        background = self.backgrounds.get(
            view_name,
            "home_bg.jpg",
        )

        self.content_area.content = ft.Stack(
            expand=True,
            width=float("inf"),
            height=float("inf"),
            controls=[

                # Background image
                ft.Image(
                    src=background,
                    fit=ft.BoxFit.COVER,
                    width=float("inf"),
                    height=float("inf"),
                ),

                # Dark overlay
                ft.Container(
                    expand=True,
                    width=float("inf"),
                    height=float("inf"),
                    bgcolor="#33141414",
                ),

                # Full-width scroll area
                ft.Column(
                    controls=[
                        ft.Container(
                            content=content,
                            padding=ft.Padding(
                                left=20,
                                top=20,
                                right=20,
                                bottom=0,
                            ),
                            width=float("inf"),
                        ),
                    ],
                    expand=True,
                    spacing=0,
                    scroll=ft.ScrollMode.AUTO,
                    width=float("inf"),
                ),
            ],
        )
