"""
local variable / global variable

"""

def local(a,b):
    a=10
    b=20
    c=a*b
    return c

x= local(10,20)
print(x)