# #area of square in basic math
# side=float(input("enter the number:"))
# area=side*side
# print(area)

#area of rectangle
length=6
breadth=5
area=length*breadth
print(area)

#area of triangle
height=8
base=5
area=1/2*base*height
print(area)

#perimeter of square
side=4
perimeter=4*side
print(perimeter)

#perimeter of rectangle
length=4
breadth=5
perimeter=2*(length+breadth)
print(perimeter)


#even or odd
num=2
if(num%2==0):
    print("even")
else:
    print("odd")

#divisible by 5 not by 10
num1=25
if(num1%5==0 and num1%10!=0):
    print("stasified")
else:
    print("not satisfied")

#biggest among two numbers
a=2
b=4
if(a<b):
    print("a is bigger")
else:
    print("b is bigger")

#samllest among two numbers
a=2
b=4
if(a>b):
    print("a is smaller")
else:
    print("b is smaller")

#divisible by 2,3 and 6
num2=18
if(num2%2==0 and num2%3==0):
    print("divisible")
else:
    print("not divisible")

#voting eligibility
age=21
if(age>=19):
    print("eligible for vote")
else:
    print("not eligible for vote")

#student marks all subjects pass
maths=40
physics=50
chemistry=35
if(maths>=35 and physics>=35 and chemistry>=35):
    print("pass")
else:
    print("fail")

#students marks subject if any one subject
maths=40
physics=50
chemistry=35
if(maths>=35 or physics>=35 or chemistry>=35):
    print("pass")
else:
    print("fail")

#biggest of three numbers
a=5
b=6
c=7
if(a>b and a>c):
    print("a is biggest")
elif(b>c):
        print("b is biggest")
else:
        print("c is biggest")

#smallest of three numbers
a=5
b=6
c=7
if(a<b and a<c):
    print("a is smaller")
elif(b<c):
        print("b is smaller")
else:
        print("c is smaller")

#perfect square
import math
num=49
root=int(math.sqrt(num))
if (root*root==num):
     print("perfect square")
else:
     print("not a perfect square")

#car seat max 5
import math
members=17
cars=math.ceil(members/5)
print(cars)

#smallest number in sort
a,b,c=3,4,7
num=[a,b,c]
num.sort()
print(num[1])

#leap year or not
year=2024
if(year%4==0 and year%100!=0) or (year%400==0):
     print("leap year")
else:
     print("not a leap year")

#prime numbers from m to n
m,n=10,20
for num in range(m,n+1):
    if num>1:
        for i in range(2, int(num**0.5)+1):
            if num%i==0:
                break
        else:
            print(num,end=" ")
print()


m,n=1,10
count=0
for num in range(m,n+1):
    if num>1:
        for i in range(2, int(num**0.5)+1):
            if num%i==0:
                break
        else:
                count+=1
print(count)

#first prime number in a range
m,n=10,20
first_prime= None                                               
for num in range(m,n+1):
    if num>1:
        for i in range(2,int(num ** 0.5)+1):
            if num%i==0:
                break
        else:
                first_prime=num
                break
if first_prime:
    print(first_prime)
else:
    print("no prime found")

#last_prime
m,n=10,20
last_prime=None
for num in range(m,n+1):
    if num>1:
        for i in range (2, int(num ** 0.5)+1):
            if num%i==0:
                break
        else:
            last_prime=num
if last_prime:
    print(last_prime)
else:
    print("no prime found")

#first vowel in name
name="krishna"
vowels="aeiouAEIOU"
first_vowel=None
for ch in name:
    if ch in vowels:
        first_vowel=ch
        break
if first_vowel:
    print(first_vowel)
else:
    print("no vowel found")

#using continue   even numbers                 
n=10
for i in range(1,n+1):
    if i%2==0:
        continue
    print(i,end=" ")
print()

#using continue odd numbers
n=10
for i in range(1,n):
    if i%2!=0:
        continue
    print(i,end=" ")
print()
               
                    
#counting the prime and composite numbers
m,n=1,10
prime_count=0
composite_count=0
for num in range(m,n+1) :
    if num>1:
        for i in range(2,int(num ** 0.5)+1):
            if num%i==0:
                composite_count+=1
                break
        else:
            prime_count+=1
print(prime_count,composite_count)

#adding to numbers using function
def add(a,b):
    return a+b
a=10
b=20
print("sum",add(a,b))

#check even or odd
def check(num):
    if num%2==0:
        return "even"
    else:
        return "odd"
num=15
print(num,"is",check(num))

#prime number using function
def is_prime(num):
    if num<2:
        return False
    for i in range (2, int(num**0.5)+1):
        if num%i==0:
            return False
    return True
num=5
if is_prime(num):
    print(num," is prime")
else:
    print("not a prime number")

#factorial using recursion
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
n=5
print(factorial(n))

#fibanacci_series
def fibanacci(n):
    if n<=1:
        return n
    else:
        return fibanacci(n-1)+fibanacci(n-2)
terms=5

print("fibanacci_series",end=" ")
for i in range(terms):
    print(fibanacci(i),end=" ")

#sum of the digits
def sum_of_digits(num):
    if num==0:
        return 0
    else:
        return num%10+sum_of_digits(num//10)
num=123
print(sum_of_digits(num))

#recursion of reversing number
def rev_num(n,rev=0):
    if n==0:
        return rev
    else:
        return rev_num(n//10,rev*10+n%10)
n=123
print(rev_num(n))



    
