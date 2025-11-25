def add(a,b):
    return a+b 

def sub(a,b):
    return a-b
 
def multi(a,b):
    return a*b

def div(a,b):
    if b==0:
        return "cannot be divisible"
    else:
        a/b

print("calculator")
print ("1.Addition")
print("2.Subtraction")
print("3.Multiply")
print("4.Division")

choice= int(input(" enter your choice 1-4  : "))
a=float(input(" "))
b=float(input(" "))

if choice==1:
    print(add(a,b))
elif choice==2:
    print(sub(a,b))
elif choice==3:
    print(multi(a,b))
elif choice==4:
    print(div(a,b))
else:
    print("its not right number :")