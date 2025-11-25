def array(a):
    total = 0
    for i in a:
        total = total + i     
    return total              

n = int(input("Enter size: "))
a = list(map(int, input("Enter elements: ").split()))
print(array(a))
