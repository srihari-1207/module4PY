x=10
y=8
assert x<y, "this is error"
print(x-y)

#syntax-> assert (condition),"message"

# read diffrence between raise exception and assertion


def box(s,l,b):
    assert len(s)!=1,"legth of the symbol is not 1"
    assert l<=2,"legth is invalid"
    assert b<=2,"breadth is invalid"
    
    print(s*b)
    for _ in range(l-2):
        print(f"{s}{" "*(b-2)}{s}")
        print(s*b)

sym=int(input("enter symbol"))
length=int(input("enter length"))
breadth=int(input("enter breadth"))
box(sym,length,breadth)