l = [5,6,7,9,1,3,4,5,2,10]

#Using While Loop

print(l)
i=0
while i!=len(l):
    j=0
    while j!=(len(l)-(i+1)):
        if l[j]>l[j+1]:
            l[j],l[j+1]=l[j+1],l[j]
        j+=1
    i+=1
    print(l)
        
#Using For Loop
    
##for i in range(len(l)):
##    for j in range(len(l)-i-1):
##        if l[j]>l[j+1]:
##            l[j],l[j+1]=l[j+1],l[j]
##    print(l)
