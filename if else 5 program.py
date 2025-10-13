# 1)check if user enter correct password
# 2)check the no is positive or negative
# 3)check someone has ticket or not
# 4)check student is pass or fail
# 5)check a given year is leap or not

password=input("Enter the password:")     #1

if password=="jay shree ram":
    print("correct password")
else:
    print("wrong password")

num=int(input("enter the number:"))     #2
  
if num<0:
    print("negative number")
else:
    print("positive number ")

ticket=int(input("enter the ticket number:"))    #3

if ticket<=10:
    print("valid ticket")
else:
    print("invalid ticket")

marks=int(input("enter the marks of student:"))      #4

if marks>=40:
    print("student is pass")
else:
    print("student is fail")

year=int(input("enter the year:"))    #5

if year%4==0:
    print("leap year")

else:
    print("not a leap year")