elevi = ["Ana", "Bogdan", "Carmen", "Darius", "Elena"]
note  = [9, 7, 10, 4, 8]

elev_nou        = "Felix"
nota_elev_nou   = 6
elev_de_sters   = "Darius"

interogari_nume = ["Ana", "Mara", "Elena", "stop"]

absente = [1, 0, 2, 3, 0]

print("=== A1. Lista elevilor și notele lor ===")
for i in range(len(elevi)):
    print(f"{elevi[i]} are nota {note[i]}")

elevi_max = [elevi[i] for i in range(len(note)) if note[i] == nota_max]
elevi_min = [elevi[i] for i in range(len(note)) if note[i] == nota_min]

print(f"Nota maximă este {nota_max}, obținută de: {', '.join(elevi_max)}")
print(f"Nota minimă este {nota_min}, obținută de: {', '.join(elevi_min)}")


print("\n=== A3. Media clasei ===")
media = sum(note) / len(note)
print(f"Media clasei este: {media:.2f}")


print("\n=== A4. Elevii promovați (nota ≥ 5) ===")
for i in range(len(elevi)):
    if note[i] >= 5:
        print(elevi[i])

print("\n=== B5. +1 punct fiecărei note (max 10) ===")
for i in range(len(note)):
    note[i] = min(note[i] + 1, 10)
print("Notele actualizate:", note)


print("\n=== B6. Adăugăm elevul nou ===")
elevi.append(elev_nou)
note.append(nota_elev_nou)
print("Elevi:", elevi)
print("Note:", note)


print("\n=== B7. Ștergem elevul predefinit ===")
if elev_de_sters in elevi:
    poz = elevi.index(elev_de_sters)
    elevi.pop(poz)
    note.pop(poz)
    print(f"{elev_de_sters} a fost șters din catalog.")
else:
    print(f"{elev_de_sters} nu se află în listă.")


print("\n=== B8. Lista actualizată elev–notă ===")
for i in range(len(elevi)):
    print(f"{elevi[i]} are nota {note[i]}")


print("\n=== C9. Căutări de nume ===")
i = 0
while i < len(interogari_nume):
    nume = interogari_nume[i]
    if nume == "stop":
        break
    if nume in elevi:
        poz = elevi.index(nume)
        print(f"{nume} are nota {note[poz]}")
    else:
        print(f"{nume} nu se află în catalog")
    i += 1


print("\n=== C10. Număr promovați / respinși ===")
promovati = 0
respinși = 0
for n in note:
    if n >= 5:
        promovati += 1
    else:
        respinși += 1
print(f"Promovați: {promovati}, Respinși: {respinși}")


print("\n=== C11. Media promovaților ===")
note_promovati = [n for n in note if n >= 5]
if len(note_promovati) > 0:
    media_promovati = sum(note_promovati) / len(note_promovati)
    print(f"Media promovaților este: {media_promovati:.2f}")
else:
    print("Nu există elevi promovați.")
