rows = 5

# Upper Part
for i in range(rows):
    for j in range(rows - i - 1):
        print(" ", end="")

    for j in range(2 * i + 1):
        print(chr(65 + i), end="")

    print()

# Lower Part
for i in range(rows - 2, -1, -1):
    for j in range(rows - i - 1):
        print(" ", end="")

    for j in range(2 * i + 1):
        print(chr(65 + i), end="")

    print()