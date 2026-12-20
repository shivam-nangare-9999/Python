#1 to 100 

num = int(input("Enter the number: "))

for i in range(1, 101):
    if i % num == 0:
        print(i)