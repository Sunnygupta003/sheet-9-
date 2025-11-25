import math 
def sqr(a):
    root=math.sqrt(a)
    if root == int(root):
        return int(root)
    else:
        return -1
    
n= int(input(" "))
print(sqr(n)) 