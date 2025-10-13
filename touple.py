# define touple
my_touple=("a","b",1,2,"hello")
touple_1=1,2,4,3,6,6,7,6
print(my_touple)
print(touple_1)

# check the type
print(type(touple_1))
print(type(my_touple))

# find lenghth of touple
print("length",len(my_touple))

# find max from touple
print("maximun",max(touple_1))

# find min from touple
print("minimun",min(touple_1))

# count the no of element in touple
# c=touple_1.count(6)
print("count",touple_1.count(6))

#sum of elements of tuple
print("sum",sum(touple_1))

# find the index of element in touple
i=my_touple.index("hello")
print("index",i)

# make reverse of touple
r=tuple(reversed(my_touple))
print("reverse",r)

# make sorted tuple

s=tuple(sorted(touple_1))
print("sorted",s)

# map method

def square(x):
    return x*x

t=(1,4,3,2,5,6)
ut=map(square,t)
print(list(ut))