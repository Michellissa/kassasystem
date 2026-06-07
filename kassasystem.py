# ==========================
# KASSASYSTEM
# ==========================

produkter = {
    "Mjölk": {"pris": 18, "lager": 10},
    "Bröd": {"pris": 25, "lager": 8},
    "Smör": {"pris": 45, "lager": 5},
    "Ost": {"pris": 65, "lager": 4},
    "Ägg": {"pris": 35, "lager": 12}
}


def visa_produkter():
    print("\n===== LAGER =====")
    for namn, info in produkter.items():
        print(f"{namn:<10} Pris: {info['pris']} kr | Lager: {info['lager']}")
    print()


def nytt_kop():
    kundvagn = []
    totalsumma = 0

    while True:
        visa_produkter()

        produkt = input("Ange produkt (eller 'klar'): ").strip()

        if produkt.lower() == "klar":
            break

        if produkt not in produkter:
            print("Produkten finns inte.")
            continue

        try:
            antal = int(input("Antal: "))

            if antal <= 0:
                print("Antalet måste vara större än 0.")
                continue

            if antal > produkter[produkt]["lager"]:
                print("Det finns inte tillräckligt många i lager.")
                continue

            pris = produkter[produkt]["pris"]
            delsumma = pris * antal

            kundvagn.append((produkt, antal, pris, delsumma))

            totalsumma += delsumma
            produkter[produkt]["lager"] -= antal

            print(f"{antal} st {produkt} tillagd.")

        except ValueError:
            print("Ange ett giltigt antal.")

    if len(kundvagn) == 0:
        print("Inga produkter valdes.")
        return

    print("\n========== KVITTO ==========")

    for produkt, antal, pris, delsumma in kundvagn:
        print(f"{produkt:<10} {antal} st x {pris} kr = {delsumma} kr")

    print("----------------------------")
    print(f"Totalt att betala: {totalsumma} kr")

    while True:
        try:
            betalt = float(input("Kunden betalar: "))

            if betalt < totalsumma:
                print(f"Saknas {totalsumma - betalt:.2f} kr.")
                continue

            vaxel = betalt - totalsumma

            print("\n===== BETALNING =====")
            print(f"Totalt: {totalsumma:.2f} kr")
            print(f"Betalt: {betalt:.2f} kr")
            print(f"Växel: {vaxel:.2f} kr")
            print("Tack för köpet!")

            break

        except ValueError:
            print("Ange ett giltigt belopp.")


def fyll_pa_lager():
    visa_produkter()

    produkt = input("Vilken produkt vill du fylla på? ").strip()

    if produkt not in produkter:
        print("Produkten finns inte.")
        return

    try:
        antal = int(input("Hur många vill du lägga till? "))

        if antal <= 0:
            print("Antalet måste vara större än 0.")
            return

        produkter[produkt]["lager"] += antal

        print(f"Lagret uppdaterat!")
        print(f"Nytt lager för {produkt}: {produkter[produkt]['lager']}")

    except ValueError:
        print("Ange ett giltigt antal.")


def lagg_till_produkt():
    namn = input("Produktnamn: ").strip()

    if namn in produkter:
        print("Produkten finns redan.")
        return

    try:
        pris = float(input("Pris: "))
        lager = int(input("Startlager: "))

        if pris <= 0 or lager < 0:
            print("Ogiltiga värden.")
            return

        produkter[namn] = {
            "pris": pris,
            "lager": lager
        }

        print(f"{namn} har lagts till.")

    except ValueError:
        print("Ange giltiga värden.")


# ==========================
# HUVUDMENY
# ==========================

while True:
    print("\n========================")
    print("      KASSASYSTEM")
    print("========================")
    print("1. Nytt köp")
    print("2. Visa lager")
    print("3. Fyll på lager")
    print("4. Lägg till ny produkt")
    print("5. Avsluta")

    val = input("Välj alternativ: ")

    if val == "1":
        nytt_kop()

    elif val == "2":
        visa_produkter()

    elif val == "3":
        fyll_pa_lager()

    elif val == "4":
        lagg_till_produkt()

    elif val == "5":
        print("Programmet avslutas.")
        break

    else:
        print("Ogiltigt val.")