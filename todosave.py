import json

TIEDOSTO = "tasks.json"


# Lukee tehtävät JSON-tiedostosta ja palauttaa ne listana
def lue():
    with open(TIEDOSTO, "r", encoding="utf-8") as f:
        return json.load(f)


# Tallentaa annetun tehtävälistan JSON-tiedostoon
def tallenna(tehtavat):
    with open(TIEDOSTO, "w", encoding="utf-8") as f:
        json.dump(tehtavat, f, indent=2, ensure_ascii=False)