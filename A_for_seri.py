n = int(input("Jep n: "))

shuma = 0
faktorieli = 1

for i in range(1, n + 1):
    shuma += i
    faktorieli *= i

print("Shuma 1..n:", shuma)
print("Faktorieli i n:", faktorieli)