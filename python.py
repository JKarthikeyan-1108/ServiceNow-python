##l=list(range(10000))
##print(l[9999])

##Find Duplicate: write a function to find duplicate elements in an array.

arr=[1,2,2,3,3,4,4,5,6,7,2,8,6,]
d=dict()
res =[]
for i in arr:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1

for i in d:
    if d[i]>1:
        res.append(i)
print(res)
