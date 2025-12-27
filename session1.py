# num1=789
# temp=num1
# sum=0
# rev_num=0
# count=0
# while num1>0:
#     count+= 1
#     digit=num1%10
#     sum+=num1%10
#     rev_num=rev_num*10+digit
#     num1//=10

# print(count)
# print(sum)
# print(rev_num)
# if temp==rev_num:
#     print("palidrome number")
# else:
#     print("not a palindrome number")


num2=6
s=0
for i in range(1,num2):
    if num2%i==0:
        s+=i
if s==num2:
    print(num2,"is a perfect square")
else:
    print(num2,"not a perfect square")



















#   spy number
#   harshad number 
#   neon number
#   automorphic number
#   perfect square
#   perfect number