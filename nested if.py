# check positive and even odd

num=int(input("enter the number"))

if num>0:
    print("number is positive")
    if num%2==0:
        print("and even number")
    else:
        print("and odd number")

else:
    print("number is not positive")