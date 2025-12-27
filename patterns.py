#square
n=4
i=1
while i<=n:
    print("* "*n)
    i+=1
#square of4*2
n=4
i=1
while i<=n:
    print("* "*n*2)
    i+=1
#right angle triangle
n=4
i=1
while i<=n:
    print("* "*i)
    i+=1

#equilateral triangle
n=5
i=1
while i<=5:
    print((n-i)*" ","* " *i)
    i +=1

# n=5
# i=n
# while i<=1:
#     print((n-i)*" ","* "*i)
#     i -=1


n=5
i=1
while i<=n:
    if i==1 or i==n:
        print(n*"* ")
    else:
        print("* "+"  "*(n-2)+"* ")
    i+=1
        
