print("*** Arvude mäng ***\n")

while True:
    try:
        a = abs(int(input("Sisesta täisarv => ")))
        break
    except ValueError:
        print("See ei ole täisarv")

if a == 0:
    print("Nulliga pole mõtet midagi teha")
else:
    print("Loendame, mitu on paaris ja mitu paaritu arvu\n")
    temp = a
    paaris = 0
    paaritu = 0
    while temp > 0:
        number = temp % 10
        if number % 2 == 0:
            paaris += 1
        else:
            paaritu += 1
        temp = temp // 10
    print(f"Paaris arvude kogus: {paaris}")
    print(f"Paaritu on: {paaritu}\n")

    print("*Ümberpöörame* sisestatud arv:")
    print(a, "\n")
    b = 0
    temp = a
    while temp > 0:
        b = b * 10 + temp % 10
        temp = temp // 10
    print("*Ümberpööratud* arv:", b, "\n")

    print("Tõestame teoreem\n")
    c = a
    while c != 1:
        if c % 2 == 0:
            print(f"{c} - Paaris arv, Jagame 2.")
            c = c // 2
        else:
            print(f"{c} - Paaritu arv. Korrutame 3, liidame 1 ja jagame 2.")
            c = (3 * c + 1) // 2
    print(f"{c} - Teoreem on tõestatud")
