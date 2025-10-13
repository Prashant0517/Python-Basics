# print grade based on marks
# prind day of week based on number
# categories of temprature
# categories speed of vehical
# show menu choice based on a,b,c

marks=int(input("enter the marks:"))      #1

if marks<40:
    print("fail")
elif marks<=60:
    print("pass")
elif marks<=80:
    print("first class")
elif marks<=100:
    print("first class with distinction")
else:
    print("invalid input")

day=int(input("enter the number:"))     #2
if day==1:
    print("monday")
elif day==2:
    print("tuesday")
elif day==3:
    print("wednesday")
elif day==4:
    print("thursday")
elif day==5:
    print("friday")
elif day==6:
    print("saturday")
elif day==7:
    print("sunday")
else:
    print("invalid day")

temp=int(input("enter the temprature:"))    #3

if temp<=5:
    print("cold")
elif temp<=10:
    print("hot")
elif temp<=30:
    print("very hot")
elif temp<=50:
    print("burning")
else:
    print("not tolarate")

speed=int(input("enter the speed of vehical:"))    #4
if speed<=20:
    print("slow")
elif speed<=40:
    print("average")
elif speed<=60:
    print("fast")
elif speed<=80:
    print("fast")
elif speed<=100:
    print("super fast")
else:
    print("not safe to drive")