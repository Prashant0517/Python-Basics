# #declare decctionary
# d={1:10,2:45,3:"hi",4:3.40,4:True}
# print(d)
# print(type(d))

# d1=dict({"id":101,"name":"xyz","age":22,"class":'BE'})
# print(d1)
# print(type(d1))

# # print items from dectionary with its keys

# print("my age is",+ d1['age'])
# print("the value of 3rd content:" +d[3])

# print(d1.keys())
# print(d1.values())
# print(d1.items())

# emp={
#     "id":102,
#     "name":"ram",
#     "age":22,
#     "city":"pune"
# }

# # get method
# a=emp.get("age")   #with get method

# print(emp.get("age"))

# print(emp["city"])    #without get method

# #copy method

# d=emp.copy()
# print(d)

# # pop method

# emp.pop("age")
# print(emp)

# # popitem method
# a=emp.popitem()
# print(a)

# #sorted method

# name={
#     1:"ram",
#     3:"sham",
#     2:"radha",
#     4:"reva",
#     6:"sita"
# }

# print(sorted(name.keys()))
# print(sorted(name.values()))
# print(sorted(name.items()))

# # update method

# name.update({7:"sumit"})
# print(name)

# # setdefault method

# name.setdefault(8,"sita")
# print(name)

# for i,j in name.items():
#     print(i,j)


## list to dict
# a=[1,2,3,4,5]
# b=["abc","xyz","pqr","aaa","bbb"]
# c={}

# for i in range(0,5):
#     c.update({a[i]:b[i]})
# print(c)