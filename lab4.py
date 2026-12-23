seuil = 10
notes = []

while True:
    entree = input("Entrez une note ou 'stop' : ").strip()

    if entree.lower() == "stop":
        break

    try:
        note = float(entree)
        notes.append(note)
    except ValueError:
        print("Valeur incorrecte, merci d'entrer un nombre.")

for index, note in enumerate(notes, start=1):
    if note >= seuil:
        statut = "Admis"
    else:
        statut = "Refusé"

    print(f"Étudiant {index} : note {note} → {statut}")