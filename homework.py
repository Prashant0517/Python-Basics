# # area of triangle
# height=int(input("enter the height of the triangle:"))
# base=int(input("enter the base of the triangle:"))
# result=0
# def area(height,base):
#     result=1/2*height*base
#     print("area of triangle:",result)
# area(height,base)

# #addition of 2 variables
# a=int(input("enter the no 1:"))
# b=int(input("enter the 2nd no:"))
# def add(a,b):
#     print("addition is:",a+b)
# add(a,b)

# #check ovel or not
# user=input("enter the alphabet:")
# def check(user):
#     if user=="a" or user=="e" or user=="i" or user=="o" or user=="u":
#         print("it is an ovel")
#     else:
#         print("it is not an ovel")

# check(user)

# #fibonacci series
# def fibo(n):
#     a=0
#     b=1
#     if n<0:
#         print("invalid output")
#     elif n==0:
#         return 1
#     elif n==b:
#         print(b)
#     else:
#         for i in range(1,n,1):
#             c=a+b
#             a=b
#             b=c
#         print(c)
# fibo(50)

#name surname
f=input("enter the name:")
l=input("enter the last name:")

def first(f):
    print(f,end=" ")
def last(l):
    print(l)
first(f)
last(l)