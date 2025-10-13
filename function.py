# def f1():
#     print("function1")

# def f2():
#     print("function")

# f1()
# f2()

## add without parameter
# def add():
#     a=2
#     b=3
#     print(a+b)
# add()

# #factorial 
# n=int(input("enter the number:"))
# def fact(n):
#     result=1
#     for i in range(n,0,-1):
#         result=result*i     
#     print(result)

# fact(n)
# def intro(name):
#     print("my name is:"+name)
# intro("abc")

# def hello(name,age,city):
#     print("my name is:",name)
#     print("my age is:",age)
#     print("my city is:",city)

# hello("ram","45","pune")
# hello(name="sham",age="20",city="nashik")
# hello(city="mumbai",name="sita",age="25")

# # default argument

# def hiii(name,age,city="mumbai"):
#     print("my name is :",name)
#     print("my age is:",age)
#     print("my city is:",city)

# hiii("ram",20)
# hiii("sham",25,"pune")

# # variable length 
# # args
# def result(name,*marks):
#     print("my name is:",name)
#     print("my marks are:",marks)

# result("ram",1,2,3,4)

# # keyword args
# def resu(name,**mark):
#     print("my name is:",name)
#     print("my marks are:",mark)
# resu("ram",h=1,i=2,j=2,k=4)

# # function practice
# def add(*num):
#     result=0
#     for i in num:
#         result+=i
#     print(result)
# add(1,2,3,4)

# function with return
def add(*num):
    result=0
    for i in num:
        result+=i
    return result
print(add(1,2,3,4,5))