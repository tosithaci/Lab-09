while True:
    print("\nZgjidh nje veprim:")
    print("1) Pershendetje")
    print("2) Shuma e dy numrave")
    print("3) Ndihme")
    print("0) Dalje")

    zgjedhja = input("Zgjedhja: ")

    if zgjedhja == '1':
        print("Pershendetje!")
        continue

    elif zgjedhja == '2':
        try:
            a = float(input("Jep a: "))
            b = float(input("Jep b: "))
            print("Shuma:", a + b)
        except ValueError:
            print("Gabim ne hyrje. Duhet te jene numra.")
        continue

    elif zgjedhja == '3':
        print("Ndihme:")
        print("1 → Shfaq pershendetje")
        print("2 → Llogarit shumen e dy numrave")
        print("3 → Përshkruan menune")
        print("0 → Dalje nga programi")
        continue

    elif zgjedhja == '0':
        print("Dalje nga programi. Mirupafshim!")
        break

    else:
        print("Zgjedhje e pavlefshme. Provo perseri.")
        continue
