def add():
    a=int(input("Enter A value:"))
    b=int(input("Enter B value:"))
    add =a + b
    print("Addition:",add)


def sub():
    a=float(input("Enter value:"))
    b=float(input("Enter value:"))
    print("Sub:",a-b)

def mul():
    a=int(input())
    b=int(input())
    print("Mul:",a*b)

def div():
    a=int(input())
    b=int(input())
    print("DIV:",a/b)
    
##add()
##sub()
##mul()
##div()


#---------#--------#--------------------#

def EvenorOdd(num):
    if num%2==0:
        print("Even")
    else:
        print("Odd")
n=11
##
##EvenorOdd(n)


#################################
n=int(input("Enter A Integer Number:"))
def PassorFail(n):
    if n%2==0:
        print("Pass")
    else:
        print("Fail")
##
##PassorFail(n)

################################################3

def printrange(a,b):
    for i in range(a,b):
        print(i)

a=int(input("Enter a value:"))
b=int(input("Enter B value:"))


printrange(a,b)
