import sys
import todo

# Haetaan käyttäjän antama komento komentoriviltä
komento = sys.argv[1]

# Lisätään uusi tehtävä
if komento == "add":
    sanat = sys.argv[2:]
    todo.lisaa(sanat)
    print("Tehtävä lisätty")

# Listataan kaikki tehtävät
elif komento == "list":
    tehtavat = todo.lista()
    for i, tehtava in enumerate(tehtavat):
        print(f"{i}: {tehtava}")

# Poistetaan tehtävä annetun indeksin perusteella
elif komento == "remove":
    indeksi = int(sys.argv[2])
    todo.poista(indeksi)
    print("Tehtävä poistettu")