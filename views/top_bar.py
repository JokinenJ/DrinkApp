import flet as ft

# --------------------------------------------------------
# TOP BAR
# --------------------------------------------------------

class TopBar:

    def __init__(self, on_back, on_forward, on_about):

        self.on_back = on_back
        self.on_forward = on_forward

        # --------------------------------------------------------
        # BUTTONS
        # --------------------------------------------------------

        self.back_icon = ft.Icon(
            ft.Icons.ARROW_BACK,
            color="#514B42",
            size=32,
            semantics_label="Go back"
        )

        self.back_button = ft.Container(
            content=self.back_icon,
            width=48,
            height=48,
            alignment=ft.Alignment.CENTER,
            on_click=None,
        )


        self.forward_icon = ft.Icon(
            ft.Icons.ARROW_FORWARD,
            color="#514B42",
            size=32,
            semantics_label="Go forward",
        )

        self.forward_button = ft.Container(
            content=self.forward_icon,
            width=48,
            height=48,
            alignment=ft.Alignment.CENTER,
            on_click=None,
        )


        self.about_button = ft.Container(
            content=ft.Text(
                "About DrinkApp",
                size=13,
                color="#B6A58D",
                weight=ft.FontWeight.W_500,
            ),
            width=128,
            height=48,
            alignment=ft.Alignment.CENTER,
            on_click=on_about,
        )

        # --------------------------------------------------------
        # TOP BAR LAYOUT
        # --------------------------------------------------------

        self.content = ft.Container(
            content=ft.Row(
                controls=[
                    ft.Row(
                        controls=[
                            self.back_button,
                            self.forward_button,
                        ],
                        spacing=0,
                    ),
                    ft.Container(expand=True),
                    self.about_button,
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            width=float("inf"),
            height=55,
            padding=ft.Padding.symmetric(horizontal=8),
            border=ft.Border(
                bottom=ft.BorderSide(1, "#38342D"),
            ),
        )

    # --------------------------------------------------------
    # BUTTON STATES AND VISIBILITY
    # --------------------------------------------------------
    
    def set_navigation_state(self, can_go_back, can_go_forward):

        active_color = "#C49A5A"
        inactive_color = "#514B42"

        self.back_icon.color = (
            active_color if can_go_back else inactive_color
        )

        self.forward_icon.color = (
            active_color if can_go_forward else inactive_color
        )

        self.back_button.on_click = (
            self.on_back if can_go_back else None
        )

        self.forward_button.on_click = (
            self.on_forward if can_go_forward else None
        )

    # About button visibility
    def set_about_visible(self, visible):
        self.about_button.visible = visible

