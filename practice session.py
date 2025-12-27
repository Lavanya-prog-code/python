##sum of 1 to n natural numbers
#for loop
sum=0
for i in range(1,101):
    sum+=i
print(sum)

#while loop
i=1
sum=0
while i <=100:
    sum+=i
    i+=1
print(sum)

##print numbers 1 to n
#for loop
n=6
for i in  range(1,n):
    print(i)

#while loop
i=1
n=6
while i<=n:
    print(i)
    i+=1

##print numbers m to n
#for loop
m=3
n=7
for i in range(m,n+1):
    print(i)

#while loop
m=3
n=7
i=m
while i<=n:
    print(i)
    i +=1

##print numbers n to 1 in reverse
#for loop
n=10
for i in range(n,0,-1):
    print(i)

#while loop
n=10
i=n
while i>=1:
    print(i)
    i -=1

##print numbers m to n in reverse
#for loop
n=2
m=10
for i in range(m,n-1,-1):
    print(i)

#while loop
n=2
m=10
i=m
while i>=n:
    print(i)
    i -=1

##factorial to the given number and count the numbers
#for loop
n=6
fact=1
count=0
for i in range(1,n+1):
    fact*=i
    count+=1
print(fact)
print(count)

##even numbers from 1 to 100
for i in range(1,101):
    if i%2==0:
        print(i)

##odd numbers from 1 to 100
i=1
while i<=100:
    if i%2!=0:
        print(i)
    i+=1


##palindrome number
num1=153
temp=num1
rev_num=0
while num1 > 0:
    digit=num1%10
    rev_num=rev_num*10+digit
    num1//=10
if temp==rev_num:
    print(temp,"is palindrome number")
else:
    print(temp,"is not a palindrome number")
