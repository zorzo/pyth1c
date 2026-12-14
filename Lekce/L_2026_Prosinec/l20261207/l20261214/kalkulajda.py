cislo_1 = float(input("Zadejte první číslo: "))
cislo_2 = float(input("Zadejte druhé číslo: "))
operace = input("Zadejte operaci (+, -, *, /, //, %): ").strip()

match operace:
    case "+" | "plus":
        print (f"\nVásledek: {cislo_1}+{cislo_2} = {cislo_1 + cislo_2}")
    case "-" | "minus":
            print (f"\nVásledek: {cislo_1}-cislo_2} = {cislo_1 - cislo_2}")
    case "*" | "krat":
            print (f"\nVásledek: {cislo_1}*{cislo_2} = {cislo_1 * cislo_2}")
    case "/" | "deleno":
            if cislo_2 == 0:
                print("\nChyba: Dělení nulou není povoleno.")
            else:
                print (f"\nVásledek: {cislo_1}/{cislo_2} = {cislo_1 / cislo_2}")
    case "//":
            if cislo_2 == 0:
                print("\nChyba: Dělení nulou není povoleno.")
            else:
                print (f"\nVásledek: {cislo_1}//{cislo_2} = {cislo_1 // cislo_2}")
    case "%":
            if cislo_2 == 0:
                print("\nChyba: Dělení nulou není povoleno.")
            else:
                print (f"\nVásledek: {cislo_1}%{cislo_2} = {cislo_1 % cislo_2}")