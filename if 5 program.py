# 1)check if temprature is greather than 30c
# 2)check the entered name is admin
# 3)check if student scores more than 90 marks
# 4)eligible for voteing 
temp=int(input("enter the temprature:"))    #1    

if temp>=30:
    print("there is very hot")

name=input("enter the name of admin:")       #2

if name=="admin":
    print("loged in")

student=int(input("enter the marks:"))    #3

if student>=90:
    print("first class with distinction")

vote=int(input("enter the age:"))    #4

if vote>=18:
    print("right to vote")