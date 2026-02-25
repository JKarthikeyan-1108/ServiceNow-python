l=[6,5,4,3,2,11,9]

def insertion_sort(l):
    for i in range(1,len(l)):
        key = i 

    while key >0 and l[key] < l[key -1]:
        l[key],l[key-1]=l[key-1],l[key]
        key-=1

    return l

print(insertion_sort(l))
