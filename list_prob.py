"""
def a function
5
number 1 = 100
number 2 = 200
number 3 = 300
number 4 = 400
number 5 = 500"""

def sum():
    lst = []
    user = int(input("Enter the number of elements you want to add: "))
    for i in range(user):
        num = int(input("Enter the number: "))
        lst.append(num)
    total = sum(lst)
    print("The sum of the numbers is:", total)

sum()