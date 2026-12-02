import httpx

# ============================================================
# API CONFIGURATION & REQUESTS
# ============================================================

API_URL = "https://www.thecocktaildb.com/api/json/v1/1"

async def get_drinks(endpoint, params=None):

    async with httpx.AsyncClient(timeout=15) as client:

        response = await client.get(
            f"{API_URL}/{endpoint}",
            params=params,
        )

        response.raise_for_status()

        return response.json()

# ============================================================
# SEARCH COCKTAILS
# ============================================================

async def search_cocktails(query, drink_type="All"):

    all_drinks = []

    if query:

        # Single-letter search
        if len(query) == 1 and query.isascii() and query.isalpha():

            name_data = await get_drinks(
                "search.php",
                {"f": query.lower()},
            )

            name_drinks = name_data.get("drinks") or []

            if isinstance(name_drinks, list):
                all_drinks = name_drinks

        # Normal name search
        else:

            name_data = await get_drinks(
                "search.php",
                {"s": query},
            )

            name_drinks = name_data.get("drinks") or []

            if isinstance(name_drinks, list):
                all_drinks = name_drinks

    # Remove duplicates
    unique_drinks = []
    seen_ids = set()

    for drink in all_drinks:

        drink_id = drink.get("idDrink")

        if not drink_id or drink_id in seen_ids:
            continue

        seen_ids.add(drink_id)
        unique_drinks.append(drink)

    # Filter by drink type
    if drink_type != "All":

        expected_type = drink_type.replace(
            "_", " "
        ).casefold()

        filtered_drinks = []

        for drink in unique_drinks:

            actual_type = (
                drink.get("strAlcoholic") or ""
            ).replace("_", " ").strip().casefold()

            if actual_type == expected_type:
                filtered_drinks.append(drink)

        unique_drinks = filtered_drinks

    # Sort search results
    search_term = query.casefold().strip()

    unique_drinks.sort(
        key=lambda drink: (
            not drink.get("strDrink", "").casefold().startswith(search_term),
            drink.get("strDrink", "").casefold(),
        )
    )

    return unique_drinks
