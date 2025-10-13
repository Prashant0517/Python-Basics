# # lambda function
# x=int(input("enter the no:"))
# y=int(input("enter the no 2:"))
# add=lambda x,y:x+y
# addition=add(x,y)
# print(addition)


# # even from list
# x=[1,2,3,4,5,6]
# even=list(filter(lambda n:n%2==0,x))
# print("list of even is:"even)

# # square of list 

# x=[1,2,3,4,5,6]
# square=list(map(lambda n:n*n,x))
# print("list of square is:"square)

# # cube of list element
# x=[1,2,3,4,5,6]
# cube=list(map(lambda n:n*n*n,x))
# print("list of cubes is:",cube)

# # sort the list element

# x=[("xyz",20),("abc",50),("mno",60),("pqr",70)]
# lis=list(sorted(x,key=lambda s:s[1]))
# print(lis)

# sort descending
x=[("abc",80),("def",70),("pqr",50)]
lis=list(sorted(x,key=lambda p:p[1] ,reverse=True))

print(lis)