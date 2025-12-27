a=10
b=8
if(a>b):
    print("a is bigger")
else:
    print("b is bigger")



a=5
b=6
c=8
if(a>c):
    print("a is bigger")
elif(b<c):
    print("b is bigger")
else:
    print("c is bigger")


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




num=10
if num<0:
    print("posiyive")
elif(num==0):
    print("zero")

else:
    print("negetive")

