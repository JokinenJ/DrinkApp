
import re
from playwright.sync_api import Page, expect

APP_URL = "http://localhost:8550"

# Taukojen peruspituus millisekunteina
PAUSE_MS = 600


# ============================================================
# APUFUNKTIOT
# ============================================================

def enable_flutter_semantics(page: Page):
    """Aktivoi Flutterin saavutettavuuspuun."""
    placeholder = page.locator("flt-semantics-placeholder")
    placeholder.wait_for(state="attached", timeout=15000)
    placeholder.dispatch_event("click")


def open_app(page: Page):
    page.goto(APP_URL)
    enable_flutter_semantics(page)


def pause(page: Page, ms: int = PAUSE_MS):
    """Odottaa hetken, jotta testin etenemistä ehtii seurata."""
    page.wait_for_timeout(ms)


def type_in_search(page: Page, text: str):
    """Tyhjentää hakukentän ja kirjoittaa uuden hakusanan."""
    search_box = page.get_by_role("textbox").first
    expect(search_box).to_be_visible(timeout=10000)
    search_box.click()
    pause(page, 180)

    page.keyboard.press("Control+A")
    page.keyboard.press("Backspace")
    pause(page, 240)

    if text:
        page.keyboard.type(text, delay=72)


def wait_for_recipe(page: Page):
    """Odottaa reseptin latautumista ja varmistaa sen sisällön."""
    expect(
        page.get_by_text("Loading recipe details...")
    ).to_be_hidden(timeout=15000)

    expect(
        page.get_by_text("INGREDIENTS", exact=True)
    ).to_be_visible(timeout=10000)

    expect(
        page.get_by_text("INSTRUCTIONS", exact=True)
    ).to_be_visible(timeout=10000)


def click_back(page: Page):
    """Klikkaa TopBarin takaisin-nuolta."""
    page.mouse.click(32, 27)


def click_forward(page: Page):
    """Klikkaa TopBarin eteenpäin-nuolta."""
    page.mouse.click(80, 27)


# ============================================================
# 1. ETUSIVU, PÄIVÄN DRINKKI JA SOVELLUKSEN PAINIKKEET
# ============================================================

def test_home_todays_pick_and_buttons(page: Page):
    open_app(page)

    # Etusivun ja päivän drinkin latautuminen
    todays_pick = page.get_by_text("Today's Pick", exact=True)
    expect(todays_pick).to_be_visible(timeout=15000)
    pause(page)

    # Avataan päivän drinkin resepti
    view_recipe_button = page.get_by_role(
        "button",
        name="View Recipe",
        exact=True,
    )

    expect(view_recipe_button).to_be_visible(timeout=10000)
    view_recipe_button.click()

    wait_for_recipe(page)
    pause(page, 1500)

    # Palataan etusivulle
    page.get_by_text("Home", exact=True).click()
    expect(todays_pick).to_be_visible(timeout=10000)
    pause(page, 600)

    # Surprise Me avaa satunnaisen reseptin
    page.get_by_text("Surprise Me", exact=True).click()
    wait_for_recipe(page)
    pause(page, 1500)

    # Avataan About-näkymä
    page.get_by_text("About DrinkApp", exact=True).click()
    pause(page, 1200)

    # Palataan etusivulle
    page.get_by_text("Home", exact=True).click()
    expect(todays_pick).to_be_visible(timeout=10000)
    pause(page)


# ============================================================
# 2. HAKU, SUODATTIMET JA SUOSIKIT
# ============================================================

def test_search_filters_and_favorites(page: Page):
    open_app(page)

    page.get_by_text("Search", exact=True).click()
    expect(
        page.get_by_text("Drink type", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page)

    # --------------------------------------------------------
    # Virheelliset hakusyötteet
    # --------------------------------------------------------

    # Pelkät välilyönnit
    type_in_search(page, "   ")
    pause(page, 900)
    expect(page.get_by_text("Drink type", exact=True)).to_be_visible()

    # Erikoismerkit
    type_in_search(page, "!@#$%^&*()")
    pause(page, 1080)
    expect(page.get_by_text("Drink type", exact=True)).to_be_visible()

    # Olematon drinkki
    type_in_search(page, "xyz_ei_olemassa_999")
    pause(page, 1200)

    expect(
        page.get_by_role("button", name="Mojito", exact=True)
    ).to_be_hidden()

    # --------------------------------------------------------
    # Mojito: haku ja alkoholisuodattimet
    # --------------------------------------------------------

    type_in_search(page, "Mojito")

    mojito_btn = page.get_by_role(
        "button", name="Mojito", exact=True
    ).first

    expect(mojito_btn).to_be_visible(timeout=15000)
    pause(page, 1200)

    # Non-Alcoholic piilottaa alkoholillisen Mojiton
    page.get_by_role(
        "button", name="Non-Alcoholic", exact=True
    ).click()
    expect(mojito_btn).to_be_hidden(timeout=10000)
    pause(page, 900)

    # Alcoholic tuo Mojiton takaisin
    page.get_by_role(
        "button", name="Alcoholic", exact=True
    ).click()
    expect(mojito_btn).to_be_visible(timeout=15000)
    pause(page, 900)

    # All näyttää kaikki drinkit
    page.get_by_role("button", name="All", exact=True).click()
    expect(mojito_btn).to_be_visible(timeout=15000)
    pause(page, 900)

    # --------------------------------------------------------
    # Mojiton resepti
    # --------------------------------------------------------

    mojito_btn.click()
    wait_for_recipe(page)
    pause(page, 1500)

    # --------------------------------------------------------
    # Mojito: suosikkeihin lisääminen ja poistaminen
    # --------------------------------------------------------

    add_fav_btn = page.get_by_text("Add to Favorites", exact=True)
    remove_fav_btn = page.get_by_text("Remove from Favorites", exact=True)

    # Selvitetään alkuperäinen suosikkitilanne
    was_already_favorite = remove_fav_btn.is_visible()

    if was_already_favorite:
        remove_fav_btn.click()
        expect(add_fav_btn).to_be_visible(timeout=5000)
        pause(page, 600)

    # Lisätään Mojito suosikkeihin
    add_fav_btn.click()
    expect(remove_fav_btn).to_be_visible(timeout=5000)
    pause(page, 900)

    # Varmistetaan, että Mojito löytyy suosikeista
    page.get_by_text("Favorites", exact=True).click()
    expect(
        page.get_by_text("My Favorite Drinks", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page, 1200)

    fav_mojito = page.get_by_role(
        "button", name="Mojito", exact=True
    ).first

    expect(fav_mojito).to_be_visible(timeout=10000)
    pause(page, 600)

    # Avataan Mojito suosikeista
    fav_mojito.click()
    wait_for_recipe(page)
    pause(page, 1200)

    # Palautetaan alkuperäinen suosikkitilanne
    if not was_already_favorite:
        remove_fav_btn.click()
        expect(add_fav_btn).to_be_visible(timeout=5000)
        pause(page, 600)

    # Palataan hakunäkymään
    page.get_by_text("Search", exact=True).click()
    expect(
        page.get_by_text("Drink type", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page, 600)

    # Tarkistetaan, että hakutulokset säilyivät
    expect(mojito_btn).to_be_visible(timeout=10000)
    pause(page, 600)

    # --------------------------------------------------------
    # Iced Coffee: alkoholittoman drinkin suodattimet
    # --------------------------------------------------------

    type_in_search(page, "Iced Coffee")

    iced_coffee_btn = page.get_by_role(
        "button", name="Iced Coffee", exact=True
    ).first

    expect(iced_coffee_btn).to_be_visible(timeout=15000)
    pause(page, 1200)

    # Alcoholic piilottaa alkoholittoman drinkin
    page.get_by_role(
        "button", name="Alcoholic", exact=True
    ).click()
    expect(iced_coffee_btn).to_be_hidden(timeout=10000)
    pause(page, 900)

    # Non-Alcoholic tuo sen takaisin
    page.get_by_role(
        "button", name="Non-Alcoholic", exact=True
    ).click()
    expect(iced_coffee_btn).to_be_visible(timeout=15000)
    pause(page, 900)

    # Avataan Iced Coffeen resepti
    iced_coffee_btn.click()
    wait_for_recipe(page)
    pause(page, 1200)

    # Varmistetaan reseptin alkoholittomuus
    expect(
        page.get_by_text(re.compile(r"non.?alcoholic", re.I)).first
    ).to_be_visible(timeout=10000)



# ============================================================
# 3. TAKAISIN, ETEENPÄIN JA NAVIGOINTIHISTORIA
# ============================================================

def test_back_forward_and_navigation_history(page: Page):
    open_app(page)

    # Home-näkymässä kumpikaan nuoli ei saa muuttaa näkymää
    click_back(page)
    click_forward(page)

    expect(
        page.get_by_text("Today's Pick", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page)

    # Home -> Search
    page.get_by_text("Search", exact=True).click()
    expect(
        page.get_by_text("Drink type", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page)

    # Search -> Favorites
    page.get_by_text("Favorites", exact=True).click()
    expect(
        page.get_by_text("My Favorite Drinks", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page)

    # Takaisin Search-näkymään
    click_back(page)
    expect(
        page.get_by_text("Drink type", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page)

    # Takaisin Home-näkymään
    click_back(page)
    expect(
        page.get_by_text("Today's Pick", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page)

    # Eteenpäin Search-näkymään
    click_forward(page)
    expect(
        page.get_by_text("Drink type", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page)

    # Eteenpäin Favorites-näkymään
    click_forward(page)
    expect(
        page.get_by_text("My Favorite Drinks", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page)

    # Takaisin Search-näkymään
    click_back(page)
    expect(
        page.get_by_text("Drink type", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page)

    # Uusi navigointi Homeen tyhjentää eteenpäinhistorian
    page.get_by_text("Home", exact=True).click()
    expect(
        page.get_by_text("Today's Pick", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page)

    # Eteenpäin-nuoli ei enää palauta vanhaa Favorites-näkymää
    click_forward(page)
    expect(
        page.get_by_text("Today's Pick", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page)

    # --------------------------------------------------------
    # Surprise Me ja useamman arvonnan navigointihistoria
    # --------------------------------------------------------

    # Arvonta 1
    page.get_by_text("Surprise Me", exact=True).click()
    wait_for_recipe(page)
    pause(page, 1200)

    # Arvonta 2
    page.get_by_text("Surprise Me", exact=True).click()
    wait_for_recipe(page)
    pause(page, 1200)

    # Arvonta 3
    page.get_by_text("Surprise Me", exact=True).click()
    wait_for_recipe(page)
    pause(page, 1200)

    # Kolme askelta taaksepäin
    for _ in range(3):
        click_back(page)
        pause(page, 600)

    # Tarkistetaan, että päädyttiin etusivulle
    expect(
        page.get_by_text("Today's Pick", exact=True)
    ).to_be_visible(timeout=10000)
    pause(page, 1200)

    # Kolme askelta eteenpäin
    for _ in range(3):
        click_forward(page)
        pause(page, 600)

    # Tarkistetaan, että viimeinen arvontatulos palautui
    wait_for_recipe(page)
    pause(page, 1200)
