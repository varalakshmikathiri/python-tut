if False:
    print("if")
elif False:
    print("elif")
else:
    print("else")
    #nested
    if False:
        print("outer 1")
        if False:
          print("inner 1")
        else:
           print("inner")
    else:
       print("outer")
#age
age=17
if age>18 or age==18:
 print("voter")
elif age<18:
 print("voter")
else:
   print("wait")
