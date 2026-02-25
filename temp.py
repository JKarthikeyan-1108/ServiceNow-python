import time
start= time.time()

for i in range (1000):
    pass
print(time.time()-start)


#O(n^2)--> Qudratic time 
#nested loops
##arr=[1,2,34,5,6]
##
##for i in arr:
##    for j in arr:
##        print(i,j)

#O(2^n)--> Exponential Time
##def fib(n):
##    if n<=1:
##        return n
##    return fib(n-1) + fib(n-2)
##
##print(fib(5))
##    


O(n!) --->Factorial Time

def premu(s,choose="):
        
