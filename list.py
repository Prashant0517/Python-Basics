# list1=[1,0.33,"ram",True,"hello"]
# print(list1)
# print(type(list1))

# #slicing
# print(list1[1:2])

# print(list1[-4:-3])

# print(list1[2:])

# # append method

# fruits=["apple","banana","mango"]
# fruits.append(input("enter the data to be append:"))
# print(fruits)

# # take input from user in list 
# list2=[]
# n=int(input("enter the no of element in list:"))
# result=0
# for i in range(0,n):
#     element=int(input("enter element:"))
#     list2.append(element)
# print("list2=",list2)

# #gives the sum of list element

# for i in list2:
#     result+=i
# print(result)

# append list inside list
# fruits=["apple","banana","mango"]
# vegetable=["chilly","tomato","potato"]

# fruits.append(vegetable)
# print(fruits)

# # clear method
# b1=[1,3,4,0.33,"ram"]
# print(b1)
# b1.clear()
# print(b1)

# # copy method

# b3=[1,2,0.30,"ram"]
# print(b3)
# b4=b3.copy()
# print(b4)

# # count method

# l1=["apple","mango","apple","mango","banana","chiku"]
# c=l1.count("apple")
# print("apple",c )

# #index method

# fruits=["apple","mango","cherry","banana"]
# x=fruits.index("cherry")
# print("index of cherry is:",x)

# # insert method

# fruits=["apple","mango","banana","chiku"]
# print("before the insert:",fruits)
# fruits.insert(2,"papaya")
# print("print after insert:",fruits)

# #pop method
# no=[1,2,3,4,5,6,7]
# print('after pop:',no)
# no1=no.pop(2)
# print("before pop:",no)
# print("removed element:",no1)

# #reverse method
# fruits=["apple","peru","banana","chiku"]
# print("before reverse:",fruits)
# fruits.reverse()
# print("after reverse:",fruits)

# # user enter element is present in list or not
# list1=[1,2,3,4,5,6]
# search=int(input('enter the no to be search:'))
# if search in list1:
#     print("present")
# else:
#     print("absent")

# # map method
# def cube(x):
#     return x*x*x
# list1=[1,2,3,4,5]
# print(list1)
# list2=list(map(cube,list1))
# print(list2)

# def square(x):
#     return x*x
# list1=[1,2,3,4]
# print(list1)
# list2=list(map(square,list1))
# print(list2)

## sort method
# list=["ram","sham","radha","rn"]
# list.sort()
# print(list)

# list.sort(reverse=True)
# print(list)

# #sort by length of word
# def order(a):
#     return len(a)
# list=["ab","qbc","a","abcd"]
# list.sort(key=order)
# print(list)
# list.sort(reverse=True,key=order)
# print(list)
