def odd_eve():
    num = int(input("Enter to check"))
    if num % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")
    return num
user = odd_eve()
print(user)