n = int(input("Enter limit: "))

print("Cubes of Odd Numbers:")

for i in range(1, n + 1):
    if i % 2 != 0:
        print(i, "=", i ** 3)