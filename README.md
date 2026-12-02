# DrinkApp

DrinkApp on Pythonilla ja Fletillä toteutettu sovellus, jonka avulla käyttäjä voi tutustua erilaisiin drinkkeihin ja niiden ainesosiin ja valmistusohjeisiin. Sovellus hyödyntää TheCocktailDB:n rajapintaa drinkkitietojen hakemiseen.

## Käyttöliittymä

Käyttöliittymän kielenä käytetään englantia, jotta sovellus pysyy yhdenmukaisena The CocktailDB:stä haettavan datan kanssa. Käyttöliittymä on toteutettu 360 × 800 pikselin näkymään mobiililaitteisiin soveltuvuutta silmällä pitäen. Sovelluksen nykyinen toteutus toimii toistaiseksi työpöytäympäristössä.

## Sovelluksen ominaisuudet

- **Päivän drinkki (Today's Pick):** Sovellus esittelee päivittäin vaihtuvan drinkkisuosituksen.
- **Drinkin arvonta (Surprise Me):** Sovellus arpoo käyttäjälle satunnaisen drinkin.
- **Drinkkien haku (Search):** Käyttäjä voi etsiä drinkkejä nimen perusteella. Hakutuloksia voi rajata alkoholillisiin ja alkoholittomiin juomiin.
- **Suosikit (Favorites):** Käyttäjä voi lisätä drinkkejä suosikkeihinsa ja tarkastella niitä myöhemmin.
- **Tietoa sovelluksesta (About DrinkApp):** Sovelluksen yleiskuvaus ja linkit lähteisiin.

## Teknologiat

- Python 3.14.2 – ohjelmointikieli
- Flet 1.0.5 – käyttöliittymän toteutus
- HTTPX 0.28.1 – HTTP-pyynnöt ja API-yhteydet
- TheCocktailDB API – drinkkien tiedot

## Käyttöönotto

### 1. Lataa projekti

Lataa repository GitHubista ZIP-tiedostona tai kloonaa se Gitillä:

```bash
git clone https://github.com/JokinenJ/DrinkApp.git
```

Siirry tämän jälkeen projektikansioon.

### 2. Luo virtuaaliympäristö

```bash
python -m venv .venv
```

Aktivoi virtuaaliympäristö (Windows):

```bash
.venv\Scripts\activate
```

### 3. Asenna riippuvuudet

```bash
pip install -r requirements.txt
```

### 4. Käynnistä sovellus

```bash
python main.py
```

## Lähteet

**TheCocktailDB:** https://www.thecocktaildb.com/
