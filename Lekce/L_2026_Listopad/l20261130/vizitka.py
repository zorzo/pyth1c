# Vizitka
jmeno = input("Zadejte jméno: ").strip()
prijmeni = input("Zadejte příjmení: ").strip()
trida = input("Zadejte třídu: ").strip().upper()

cele_jmeno_velke = f"{jmeno} {prijmeni}".upper()
login = f"{prijmeni.lower()}.{jmeno.lower()}"
email = f"{login}@spseol.com"
pocet_pismen = len(jmeno) + len(prijmeni)

# Vykreslení vizitky;
cara = "=" * 40
print("\n" + cara)
print(f"{'SKOLNI VIZITKA': ^40}")       # ^ - AltGr + 94
print(cara)
print(f"{'Jméno a příjmení:':<20}{cele_jmeno_velke}")  # ' = AltGr + 39
print(f"{'Třída:':<20}{trida}")
print(f"{'Login:':<20}{login}")
print(f"{'Email:':<20}{email}")
print(f"{'Počet písmen:':<20}{pocet_pismen}")
print(cara)
