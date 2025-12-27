n=23579812
for i in str(n):
    if i == '0':  
        continue
    if n % int(i) != 0:
        print(i)


num1=145
temp=num1
i=0
sum_fact=0
while num1>0:
    digit=num1%10
    fact=1
    for i in range(1,digit+1):
        fact*=i
        sum_fact +=fact
        num1//=10
print(sum_fact)
if temp==sum_fact:
        print(temp,"is strong num")
else:
        print(temp,"is not a strong number")


num2=5
for i in range(num2):
     for j in range(num2):
          if i==j or i+j==num2-1:
               print("x",end=" ")
          else:
               print(" ",end=" ")
     print()