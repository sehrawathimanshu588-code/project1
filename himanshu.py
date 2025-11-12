choice = int(input("\n 1.Add \n 2.Subtract \n 3.Divided \n 4.Multiply"))
b = int(input("enter a number value : "))
c = int(input("enter a number value : "))
if choice == 1: 
     print(a+b)
elif choice == 2:
     print(a-b)
elif choice == 3:
     print(a/b)
elif choice == 4:
    print (a*b)
else :
    print("you entered wrong number")
