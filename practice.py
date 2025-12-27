#sum of two large numbers
a,b,c=55,2,98
if(a>b) and(a>c):
    if(b>c):
        print(a+b)
    else:
        print(a+c)
elif(b>c) and (b>a):
    if(a>c):
        print(b+c)
    else:
        print(a+c)
if(a>b):
        print(c+a)
else:
        print(c+b)




#rotation of the matrix
m=[[1,2,3],[4,5,6],[7,8,9]]
for i in range(len(m)):
    for j in range(len(m)-1,-1,-1):
        print(m[j][i],end=" ")
    print()


     




#user inputs
integer_1=int((input))
float=float(int(int(input)))
string=input()
a,b,c=map(int,input().split())
list1=list(map(int,input().split()))


row=int(input())
column=int(input())
matrix=[]
for i in range(n):
     l=list(map(int,input().split()))
     matrix.append(l)

