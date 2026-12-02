import flet as ft
from config import GOLD, TEXT

# ============================================================
# DETAILS VIEW
# ============================================================

class DetailsView:

    def __init__(self):

        self.drink_name = ft.Text(
            size=26,
            weight=ft.FontWeight.BOLD,
            color=TEXT,
            text_align=ft.TextAlign.CENTER,
        )

        self.drink_meta = ft.Text(
            "",
            size=13,
            color=GOLD,
            text_align=ft.TextAlign.CENTER,
            visible=False,
        )

        self.drink_image = ft.Image(
            src="",
            width=float("inf"),
            height=220,
            fit=ft.BoxFit.CONTAIN,
            visible=False,
        )

        self.ingredients = ft.Text(
            size=14,
            color=TEXT,
            text_align=ft.TextAlign.LEFT,
        )

        self.instructions = ft.Text(
            size=14,
            color=TEXT,
            text_align=ft.TextAlign.CENTER,
        )

        self.detail_status = ft.Text(
            "",
            size=16,
            color=TEXT,
            weight=ft.FontWeight.W_500,
            text_align=ft.TextAlign.CENTER,
            margin=4,
        )

        self.show_details_card = True
        self.details_card = None

        self.fav_toggle_icon = ft.Icon(
            ft.Icons.FAVORITE_BORDER,
            color=GOLD,
            size=20,
        )

        self.fav_toggle_text = ft.Text(
            "Add to Favorites",
            color=TEXT,
            size=14,
        )

    # ============================================================
    # BUILD DETAILS VIEW
    # ============================================================

    def build(self, on_toggle_favorite):

        self.details_card = ft.Container(
            content=ft.Column(
                controls=[

                    ft.Text(
                        "INGREDIENTS",
                        size=15,
                        weight=ft.FontWeight.BOLD,
                        color=GOLD,
                        text_align=ft.TextAlign.CENTER,
                    ),

                    self.ingredients,

                    ft.Container(height=8),

                    ft.Text(
                        "INSTRUCTIONS",
                        size=15,
                        weight=ft.FontWeight.BOLD,
                        color=GOLD,
                        text_align=ft.TextAlign.CENTER,
                    ),

                    self.instructions,
                ],
                spacing=10,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            bgcolor=ft.Colors.with_opacity(0.8, "#38342D"),
            padding=15,
            border_radius=12,
            margin=ft.Margin.only(top=-44, bottom=16),
            width=float("inf"),
            visible=self.show_details_card,
        )

        return ft.Column(
            controls=[

                ft.Container(
                    content=self.drink_name,
                    alignment=ft.Alignment.CENTER,
                ),

                ft.Container(
                    content=self.drink_meta,
                    alignment=ft.Alignment.CENTER,
                ),

                ft.Container(
                    content=ft.Container(
                        content=self.drink_image,
                        width=200,
                        height=200,
                        alignment=ft.Alignment.CENTER,
                        border=ft.Border.all(1.5, GOLD),
                        padding=0,
                    ),
                    width=float("inf"),
                    alignment=ft.Alignment.CENTER,
                ),

                ft.Button(
                    content=ft.Row(
                        controls=[
                            self.fav_toggle_icon,
                            self.fav_toggle_text,
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=8,
                    ),
                    on_click=on_toggle_favorite,
                    width=float("inf"),
                    height=44,
                    style=ft.ButtonStyle(
                        mouse_cursor=ft.MouseCursor.CLICK,
                        bgcolor="#242424",
                        shape=ft.RoundedRectangleBorder(
                            radius=10,
                        ),
                    ),
                ),

                self.detail_status,
                self.details_card,
            ],
            spacing=14,
            width=float("inf"),
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        )

    # ============================================================
    # UPDATE DRINK DETAILS
    # ============================================================

    def populate_drink_data(self, full_drink):

        self.drink_name.value = full_drink.get(
            "strDrink",
            "Unknown Drink",
        )

        self.drink_image.src = (
            full_drink.get("strDrinkThumb") or ""
        )
        self.drink_image.visible = bool(self.drink_image.src)

        meta_parts = [
            part.strip()
            for part in (
                full_drink.get("strAlcoholic"),
                full_drink.get("strCategory"),
                full_drink.get("strGlass"),
            )
            if part and part.strip()
        ]

        self.drink_meta.value = "  •  ".join(meta_parts)
        self.drink_meta.visible = bool(meta_parts)

        ingredient_lines = []

        for i in range(1, 16):
            ingredient = full_drink.get(f"strIngredient{i}")
            measure = full_drink.get(f"strMeasure{i}")

            if ingredient and ingredient.strip():
                amount = (measure or "").strip()
                line = f"{amount} {ingredient}".strip()
                ingredient_lines.append(f"• {line}")

        self.ingredients.value = (
            "\n".join(ingredient_lines)
            if ingredient_lines
            else "No ingredients listed."
        )

        self.instructions.value = (
            full_drink.get("strInstructions")
            or "No preparation instructions available."
        )

        self.detail_status.value = ""

        self.show_details_card = True

        if self.details_card is not None:
            self.details_card.visible = True

    # ============================================================
    # INITIAL LOADING STATE
    # ============================================================

    def prepare_for_drink(self, drink):

        self.drink_name.value = drink.get(
            "strDrink",
            "Drink",
        )

        self.drink_image.src = (
            drink.get("strDrinkThumb") or ""
        )
        self.drink_image.visible = bool(self.drink_image.src)

        self.drink_meta.visible = False

        self.ingredients.value = ""
        self.instructions.value = ""

        self.detail_status.value = "Loading recipe details..."

        self.show_details_card = False

        if self.details_card is not None:
            self.details_card.visible = False

    # ============================================================
    # FAVORITE BUTTON STATE
    # ============================================================

    def update_favorite_button(self, is_favorite):

        if is_favorite:
            self.fav_toggle_icon.icon = ft.Icons.FAVORITE
            self.fav_toggle_text.value = "Remove from Favorites"

        else:
            self.fav_toggle_icon.icon = ft.Icons.FAVORITE_BORDER
            self.fav_toggle_text.value = "Add to Favorites"

    # ============================================================
    # STATUS MESSAGE
    # ============================================================

    def set_status(self, message):

        self.detail_status.value = message

        self.show_details_card = False

        if self.details_card is not None:
            self.details_card.visible = False
