# check largest element
no1=int(input("enter the first number:"))
no2= int(input("enter the second number:"))
no3=int(input("enter the third number:"))

if no1>no2 or no1>no3:
    print("no 1 is larger")

elif no2>no1 or no2>no3:
    print("no 2 is larger")

elif no3>no1 or no3>no2:
    print("no 3 is larger")

else:
    print("all three are equal")