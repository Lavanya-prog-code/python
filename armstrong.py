num1=int(input("enter number"))
temp=num1
sum=0
#count=len(str(num1))   , method1
num2=num1
count=0
while num2>0:
    num1//=10
    count +=1
    # print(count)

while num1>0:
    rem=num1%10
    print(rem)
    sum +=rem**count
    num1//=10
print(sum)
if sum==temp:
    print("armstrong number")
else:
    print("not armstrong")




1