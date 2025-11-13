choice = int(input("1.add \n 2.subtract\n 3.multiply \n 4.divide\n"))
a = int(input("enter a number: "))
b = int(input("enter a number: "))
if choice == 1:
           print(a+b)
elif choice == 2:
    print(a-b)
elif choice == 3:
    print(a*b)
elif choice == 4:
    print(a/b)
else :
    print("you entered a wrong number")
