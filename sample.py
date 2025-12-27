num1=input('enter num1')
num2=input('enter num2')
print(num1+num2)


print(int(num1)+int(num2))


num1=float(input('enter num1'))
num2=float(input('enter num2'))
print(num1*num2)
print(num1/num2)
print(num1//num2)


num1=3+5j
print(int(num1))

print(bool(num1))


# num1=0+0j
# print(bool(num1


# str1="good morning"
# print(list(str1))



num=29
binary=bin(num)
print("binary of", num, "is" ,binary)


binary_str="10010"
num=int(binary_str,2)
print(binary_str,"is",num)



print(2 and 3)
print(0 and 2)
print(""and'balayya')

print(0 and "")
print(0 or 2)
print(3 or 2)
print(-5 or 0)
print(9&7)

print(9 ^ 7)








num1=-1
if(num1>0):
    print("positive")
    print("something")
else:
    if(num1==0):
        print("zero")
    else:
        if(num1==-1):
            print("-1")
        else:
            print("negetive number")


num1=5
if(num1==5):
    print("5 star")
elif(num1==6):
    print("6")
elif(num1<0):
    print("positive")
elif(num1==0):
    print("zero")
elif(num1==-1):
    print("-1")
else:
    print("negetive")




marks=95
if(marks>=90):
    print("grade is A")
elif(marks<=75):
    print("grade is B")
elif(marks<=60):
    print("grade is C")
elif(marks<=40):
    print("grade is D")
else:
    print("fail")





unit=float(input("enter the units"))
if(unit>=300):
    print("")


roll="class1 roll1"
roll_no=0

for roll in range(1,30):
    print("class1","roll",roll_no)
count=0
for class_no in range(1,11):
    if class_no % 2==0:
      for roll_no in range(1,31):
        
            print("class",class_no,"roll",roll_no)


class_no=0
while class_no in range(0,10):
    class_no +=1
    print("class",class_no)


class_no=1
while class_no < 11:
       
       roll_no=1

       while roll_no <31:
        print("class",class_no,"roll",roll_no)
        roll_no +=1
        class_no +=1

class_no=1
while class_no < 11:
    roll_no=1
    while roll_no < 31:
        print("class",class_no,"roll",roll_no)
        roll_no +=1

    class_no +=1

for i in range(1,31):
    print(i*2567)
    break