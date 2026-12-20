""" Reverse the numbers from start to stop using for loop """


m = int(input("Enter the start Number: "))
n = int(input("Enter the stop Number:  "))
for i in range(n, m-1, -1):
    print(i)