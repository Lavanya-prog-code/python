def simple_calculator(num1=25,num2=10):
    print(num1+num2)
    print(num1-num2)
    print(num1*num2)
    if num2!=0:
        print(num1//num2)
        print(num1%num2)
        print(num1/num2)
    else:
        print("division by zero is positive")
simple_calculator(5,10)
#default arguments
simple_calculator()


#parameter without a default is following parameter with default error
#we have to write default parameters at last after non default parameters the only we did not get the error



#this will gives the error and only last function is executed so we use arbitary arguments
# arbitary arguments
# def sum(a,*b):
#     print(a)
#     print(b)
    #in this it will take first value as a and in b it will take all the remaining values in arguments


# def sum(a, *b):
#     temp=a
#     for i in b:
#         temp=temp+i
#     print(temp)

    

    #keyword arbtary arguments

def connect_to_db(*args):
    print(args)

connect_to_db('localhost=3000','2345','3300','2243')


def connect_to_db1(**kargs):
    print(kargs)
    print(type(kargs))

connect_to_db1(db_loc='localhost:3000',db_pool='3300',db_password='2243')


def even_or_odd(a):
    if(a%2==0):
        return "even"
    else:
        return "odd"

b=even_or_odd(29)
print(b)








