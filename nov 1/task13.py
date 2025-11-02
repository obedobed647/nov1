a=int(input("enter age:"))
if a>=18:
    print("eligible for vote")
else:
    print(" not eligible for vote")
    a=18-a
    print(a,"years to go")
