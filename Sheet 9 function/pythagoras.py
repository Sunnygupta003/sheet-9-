import math

def pythagorus(a,b):
    c=math.sqrt(a**2 + b**2)
    return c 


a=int(input(" "))
b=int(input(" "))
print(pythagorus(a,b))