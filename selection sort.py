l = [7,4,6,2,2,9]
print(l)
##
    ##for i in range(len(l)-1):   #----->          #i=0 k=1 
##    k=i+1                                    #l[1]<l[0]
##                                                #4<7
##    while l[k]<l[i]:
##        l[k],l[i]=l[i],l[k]
##        k-=1
##        i-=1
##
##        

for i in range(1,len(l)-1):
    k=l[i]
    j = i-1
    while k< l[j] and j>=0:
        l[j+1]=l[j]
        j-=1
    l[j+1]=k
    print(l)

    
