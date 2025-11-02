a=int(input("enter age:"))
if a<=13:
      print("child")
      if a>13 and a<19:
         print("teen")
         if a>20 and a<59:
            print("adult")
            if a>=60:
                print("senior citizen")
            else:
                  print("not a senior citizenship")
         else:
              print("not a adult")
      else:
          print("not a teen")
else:
    print("not a child")
     
