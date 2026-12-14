vek = int(input("Zadejte svůj věk: "))

if not (0 <= vek <= 150):
    print("Neplatný věk. Zadejte číslo mezi 0 a 150.")
else:
    if vek < 6:
        kategorie = "předškolák"
        zakladni_cena = 0.0
    elif vek < 18:
        kategorie = "student"
        zakladni_cena = 150.0
    if vek < 66:
            kategorie = "dospělý"
            zakladni_cena = 250.0
    else:
        kategorie = "senior"
        zakladni_cena = 140.0

karta = input("Máte slevovou kartu? (ano/ne): ").strip().lower()
cena_po_sleve = zakladni_cena * 0.8 if karta == "ano" else zakladni_cena

print(f"Vaše kategorie: {kategorie}")
print(f"Základní cena: {zakladni_cena:.2f} Kč")
print(f"Cena po slevě: {cena_po_sleve:.2f} Kč")