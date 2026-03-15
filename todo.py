import todosave


# Lisää uuden tehtävän listaan ja tallentaa sen tiedostoon
def lisaa(sanat):
     tehtava = " ".join(sanat)
     tehtavat = todosave.lue()
     tehtavat.append(tehtava)
     todosave.tallenna(tehtavat)

#Rikki oleva versio esimerkiksi videolle.
""" def lisaa(sanat):
    tehtava = " ".join(sanat)
    tehtavat = todosave.lue()
    tehtavat += tehtava
    todosave.tallenna(tehtavat) """


# Palauttaa kaikki tallennetut tehtävät
def lista():
    return todosave.lue()


# Poistaa yhden tehtävän listasta ja tallentaa muutoksen
def poista(indeksi):
    tehtavat = todosave.lue()
    tehtavat.pop(indeksi)
    todosave.tallenna(tehtavat)