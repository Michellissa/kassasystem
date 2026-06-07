# Kassasystem

Ett kassasystem i Python med lagerhantering. Byggt för inlärning – koden förklaras steg för steg nedan.

---

## `produkter` (rad 5–11)

```python
produkter = {
    "Mjölk": {"pris": 18, "lager": 10},
    "Bröd": {"pris": 25, "lager": 8},
    "Smör": {"pris": 45, "lager": 5},
    "Ost": {"pris": 65, "lager": 4},
    "Ägg": {"pris": 35, "lager": 12}
}
```

En dictionary som lagrar alla produkter. Varje produkt är i sin tur en dictionary med `pris` och `lager` (antal i lager). Detta är programmets databas – all data finns i minnet och försvinner när programmet stängs.

---

## `visa_produkter()` (rad 14–18)

```python
def visa_produkter():
    print("\n===== LAGER =====")
    for namn, info in produkter.items():
        print(f"{namn:<10} Pris: {info['pris']} kr | Lager: {info['lager']}")
    print()
```

Går igenom dictionaryn `produkter` och skriver ut varje produkts namn, pris och lagersaldo. Anropas från menyn och inuti `nytt_kop()` så användaren ser vad som finns.

- `for namn, info in produkter.items()` – loopar över alla produkter
- `{namn:<10}` – vänsterjusterar namnet med 10 teckens bredd för snygg utskrift

---

## `nytt_kop()` (rad 21–92)

Hanterar hela köpflödet: kundvagn, kvitto och betalning.

### Kundvagn (rad 22–59)

```python
    kundvagn = []
    totalsumma = 0
```

En tom lista som kommer att lagra tuples med `(produkt, antal, pris, delsumma)` och en variabel för totalsumman.

```python
    while True:
        visa_produkter()
        produkt = input("Ange produkt (eller 'klar'): ").strip()
        if produkt.lower() == "klar":
            break
```

Loopar tills användaren skriver "klar". Visar lagret varje varv. `.strip()` tar bort onödiga mellanslag.

```python
        if produkt not in produkter:
            print("Produkten finns inte.")
            continue
```

Kontrollerar att produktnamnet finns i dictionaryn. `continue` hoppar tillbaka till början av loopen utan att fråga efter antal.

```python
        try:
            antal = int(input("Antal: "))
            if antal <= 0:
                print("Antalet måste vara större än 0.")
                continue
            if antal > produkter[produkt]["lager"]:
                print("Det finns inte tillräckligt många i lager.")
                continue
```

`try` fångar upp om användaren skriver något som inte är ett heltal (`ValueError`). Kontrollerar att antalet är positivt och att det finns tillräckligt i lager.

```python
            pris = produkter[produkt]["pris"]
            delsumma = pris * antal
            kundvagn.append((produkt, antal, pris, delsumma))
            totalsumma += delsumma
            produkter[produkt]["lager"] -= antal
```

Räknar ut delsumma, lägger till i kundvagnen, ökar totalsumman och minskar lagersaldot.

### Kvitto (rad 65–71)

```python
    print("\n========== KVITTO ==========")
    for produkt, antal, pris, delsumma in kundvagn:
        print(f"{produkt:<10} {antal} st x {pris} kr = {delsumma} kr")
    print("----------------------------")
    print(f"Totalt att betala: {totalsumma} kr")
```

Loopar igenom kundvagnen och skriver ut en kvittorad per produkt med antal, pris och delsumma.

### Betalning (rad 73–92)

```python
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
```

Loopar tills kunden betalar tillräckligt. Om betalningen är för låg visas ett felmeddelande och loopen fortsätter. När betalningen godkänns visas totalsumma, betalt belopp och växel.

---

## `fyll_pa_lager()` (rad 95–117)

```python
def fyll_pa_lager():
    visa_produkter()
    produkt = input("Vilken produkt vill du fylla på? ").strip()
    if produkt not in produkter:
        print("Produkten finns inte.")
        return
```

Visar lagret, frågar efter produktnamn och kontrollerar att den finns.

```python
    try:
        antal = int(input("Hur många vill du lägga till? "))
        if antal <= 0:
            print("Antalet måste vara större än 0.")
            return
        produkter[produkt]["lager"] += antal
        print(f"Lagret uppdaterat!")
        print(f"Nytt lager för {produkt}: {produkter[produkt]['lager']}")
```

Lägger till ett antal till produktens lagersaldo. `+=` ökar det befintliga värdet.

---

## `lagg_till_produkt()` (rad 120–143)

```python
def lagg_till_produkt():
    namn = input("Produktnamn: ").strip()
    if namn in produkter:
        print("Produkten finns redan.")
        return
```

Frågar efter nytt produktnamn och kontrollerar att det inte redan finns.

```python
    try:
        pris = float(input("Pris: "))
        lager = int(input("Startlager: "))
        if pris <= 0 or lager < 0:
            print("Ogiltiga värden.")
            return
        produkter[namn] = {"pris": pris, "lager": lager}
        print(f"{namn} har lagts till.")
```

Tar emot pris och startlager, validerar värdena och lägger till en ny post i dictionaryn `produkter`.

---

## Huvudmeny (rad 150–179)

```python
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
```

En evig loop (`while True`) som skriver ut menyn och väntar på användarens val.

```python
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
```

Matchar användarens val mot en funktion. `break` avslutar den eviga loopen och programmet terminerar. `else` hanterar ogiltiga inmatningar.

---

## Sammanfattning

| Raderna | Vad de gör |
|---------|------------|
| 5–11 | Produktdata med pris och lager |
| 14–18 | Visa alla produkter |
| 21–92 | Hela köpflödet (kundvagn, kvitto, betalning) |
| 95–117 | Fyll på lager för en produkt |
| 120–143 | Lägg till en ny produkt |
| 150–179 | Huvudmeny som styr programmet |
