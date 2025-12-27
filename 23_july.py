n=2
while n<=10:
    if n%2==0:
        print(n)
    n +=1

total=0
n=1
while n<=5:
        total +=n
        n +=1
print("sum of 1 to 5 numbers",total)

str1="hello"
if str1.isupper():
        print("upper case")
else:
        print("lower case")


n='B'
if "A"<=n<="Z":
        res=chr(ord(n)+32)
        print(res)
else:
        print("already lower case")

num1=5
for i in range(1,30):
       if num1%i==0:
              print(i) 
              