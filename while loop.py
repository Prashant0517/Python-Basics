# while loop
i=1
while i<=10:    # print values from 1 to 10
    print(i,end=" ")
    i+=1

j=10
while j>=1:    #print values from 10 to 1
    print(j,end=" ")
    j-=1

# count of digit
num=int(input("enter the number:"))    #count of digit in number
count=0
i=0
while num>0:
    count+=1
    num=num//10
print("the count is:",count)

# reverse the number 154

n=145    #reverse of the number
reverse=0
while n>0:
    digit=n%10
    reverse=reverse*10+digit
    n=n//10
print(reverse)

# sum of digit

n=1234
sum=0
while n>0:      #sum of the number
    d=n%10
    sum+=d
    n=n//10
print(sum)
