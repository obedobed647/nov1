ch=input("enter:")
if len(ch)!=1:
    print("enter a single letter")
elif ch in ['a','e','i','o','u']:
    print("vovels")
else:
    print("consonant")
