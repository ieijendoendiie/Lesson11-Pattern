print("Mirrored half pyramid of stars:")
rows = int(input("Enter the number of rows: "))

for i in range(rows):
    # Print leading spaces
    for s in range(rows - i - 1):
        print("  ", end="")
    # Print stars
    for j in range(i + 1):
        print("* ", end="")
    print()