# for loop

for i in range(1,11):      #print number from 1-10
    print(i)

for j in range(10,0,-1):   # print number from 10-1
    print(j,end=" ")

for k in range(2,61,2):      #even number from 1 to 60
    print(k,end=" ")

for l in range(1,61,2):       #odd number from 1 to 60
    print(l,end=" ")

sum=0
for m in range(1,11,1):     #give the sum after every iteration
    sum+=m 
    print(sum)
    

sum=0
for n in range(1,11,1):     #give the sum after for
    sum+=n
print(sum)

sum=0      # take the value of start and end numbers from user
n=int(input("enter the starting number:"))
m=int(input("enter the ending number:"))

for k in range(n,m+1,1):
    sum+=k
print("the sum of the numbers between n to m is:",sum)

# fibonacci series