num1=121
temp=num1
rev_num=0
while num1 >0:
    digit=num1%10
    rev_num= rev_num*10+digit
    num1//=10
    print(rev_num)
    if temp==rev_num:
            print("it is a palindrome")
    else:
            print("not a palindrome")

        # print even digits
        # print prime digits in a given number