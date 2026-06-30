"""
x=int(input())
y=int(input())
if y==0:
    raise Exception("you are dum")
print(x/y)"""

#or
"""
if y==0:
    raise ZeroDivisionError("you are dum") #in error it will be printed
print(x/y)
"""
def box(s,l,b):
    if len(s)!=1:
        raise Exception("legth of the symbol is not 1")
    if l<=2:
        raise Exception("legth is invalid")
    if b<=2:
        raise Exception("breadth is invalid")
    
    print(s*b)
    for _ in range(l-2):
        print(f"{s}{" "*(b-2)}{s}")
        print(s*b)

sym=int(input("enter symbol"))
length=int(input("enter length"))
breadth=int(input("enter breadth"))
box(sym,length,breadth)

