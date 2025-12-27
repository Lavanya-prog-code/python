# a=10
# b=8
# if(a>b):
#     print("a is bigger")
# else:
#     print("b is bigger")



# a=5
# b=6
# c=8
# if(a>c):
#     print("a is bigger")
# elif(b<c):
#     print("b is bigger")
# else:
#     print("c is bigger")




remaining_attempts=3

dp_username="abc"
dp_password="def"
while remaining_attempts>0:
    enter_username=input("enter the username")
    enter_password=input("enter the password")

    if(dp_username==enter_username)and(dp_password==enter_password):
        print("login successful")
        break
    else:
        remaining_attempts -=1
    print("login failed you still have",remaining_attempts,"attempts")
    if remaining_attempts==0:
        print("try after 24 hours")




def check_num_status(num):
    if num<0:
        print("positive")
    elif(num==0):
     print("zero")

    else:
        print("negetive")


num_input=int(input("enter a number"))




def num(age):
    res="eligible"if(age<=18) else'not eligible for vote'
print()

vote_age=int(input("enter a age"))





# def check_greatest(num1, num2):
# return num1 if num1<num2 else 'num2'














num1=float(input("enter the number"))
num2=float(input("enter the number"))
print("1.addition")
print("2.subtraction")
print("3.multiplication")
print("4.division")

choice=int(input("enter the choice"))

if choice==1:
    result=num1+num2
    print(result)
elif choice==2:
    result=num1-num2
    print(result)
elif choice==3:
    result=num1*num2
    print(result)
elif choice==4:
    result=num1/num2
else:
    if num2!=0:
        print("not possible")
    else:
        print("invalid")




def simple_cal(n1,n2,op):
    if op=="+"','"add":
        print(num1+num2)
    elif op=="-"or op=="sub":
        print(num1-num2)
    elif op=="*"or op=="mul":
        print(num1*num2)
    elif op=="/"or op=="div":
        print(num1/num2) if num2!=0 else print("not possible")
    else:
        print("invalid input")


num1=float(input("enter the number"))
num2=float(input("enter the number"))
input_op=int(input("enter the operator")).lower()

simple_cal(num1,num2,input_op)


num=1
n=15
fact=1
while num <=n:
    fact=fact*num
    num +=1
    print(fact)



    num1=1
    for num1 in range (1,100):
        print






num1=12345
#using strings
print(len(str(num1)))
str1=str(num1)
sum=0
for i in str(num1):
    sum =sum + int(i)
    print(sum)

    print(int(str(num)[::-1]))

#using number system properties
num1=2456
count=0
sum=0
while num1>0:
    rem=num%10
    print(rem)
    quo=num1//10
    num1=quo
count +=1
sum +=rem
print(count)
print(sum)

