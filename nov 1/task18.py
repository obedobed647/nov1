a=int(input("enter mark:"))
b=int(input("enter mark:"))
c=int(input("enter mark:"))

if a>=40 and b>=40 and c>=40:
    print("pass")
    if a<40 or b<40 or c<40:
        print("fail")
        if(a+b+c)/3>=90:
            print("out standing")
        else:
            print("not outstanding")
    else:
        print("not fail")
else:
    print("not pass")
