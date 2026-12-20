def lines():
    line = int(input("Enter the lines = "))

    for i in range(line):
        for j in range(i + 1):
            print("*", end=" ")
        print()

    return f"The {line} number of triangle has been created."

triangle = lines()
print(triangle)