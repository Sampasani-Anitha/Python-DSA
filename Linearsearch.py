def LinearSearch(a,key):
    n=len(a)
    for i in range(n):
        if a[i]==key:
         return i
    return -1
a=[30,20,40,60,80,22,23]
res=LinearSearch(a,1)
if res!=-1:
    print("Element is found at index:",res)
else:
    print("Element is not found:")

