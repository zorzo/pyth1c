jmeno = input("Zadejte své jméno: ").strip()
prijmeni = input("Zadejte své příjmení: ").strip()
trida = input("Zadejte svou třídu: ").strip()

cele_jmeno_velke = f"{jmeno} {prijmeni}".upper()
login = f"{prijmeni.lower()}.{jmeno.lower()}"

email = f"{login}@school.com"
pocet_pismen = len(jmeno) + len(prijmeni)
cara = "=" * 40
print("\n" + cara)
print(f"{'ŠKOLNÍ VIZITKA':^40}") 
print(cara)
print(f"{'Jméno a přimení:':<20}{cele_jmeno_velke}")
print(f"{'Třída:':<20}{trida}")
print(f"{'Školní login:':<20}{login}")
print(f"{'Školní email:':<20}{email}")
print(f"{'Počet písmen:':<20}{pocet_pismen}")
print(cara)