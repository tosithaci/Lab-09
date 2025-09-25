count = 0
total = 0.0
min_value = None
max_value = None

while True:
    txt = input("Vlera: ").lower().strip()
    if txt == "stop":
        break
    try:
        num = float(txt)
        count += 1
        total += num
        if min_value is None or num < min_value:
            min_value = num
        if max_value is None or num > max_value:
            max_value = num
    except ValueError:
        print("Vlerë e pavlefshme")
        continue

print("-----------------")
if count == 0:
    print("Nuk u dhanë të dhëna.")
else:
    mesatare = total / count
    print(f"Count: {count}")
    print(f"Min: {min_value:.2f}")
    print(f"Max: {max_value:.2f}")
    print(f"Mesatare: {mesatare:.2f}")
