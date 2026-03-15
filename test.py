import todo
import todosave

# Testataan tehtävien lisäämistä, listaamista ja poistamista. Lopuksi lista tyhjennetään.

print("Lisätään tehtäviä")
todo.lisaa(["osta", "maitoa"])
todo.lisaa(["vie", "roskat"])
todo.lisaa(["tee", "tehtävät"])

print("\nLista tehtävistä:")
tehtavat = todo.lista()
for i, t in enumerate(tehtavat):
    print(i, t)

print("\nPoistetaan yksi tehtävä")
todo.poista(1)

print("\nLista poistamisen jälkeen:")
tehtavat = todo.lista()
for i, t in enumerate(tehtavat):
    print(i, t)

print("\nPoistetaan tehtävälista")
todosave.tallenna([])

print("Testi valmis")