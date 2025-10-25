def BinarySearch(a,key):
    n=len(a)
    l=0
    r=n-1
    while l<=r:
        m=(l+r)//2
        if key==a[m]:
           return m
        elif key<a[m]:
           r=m-1
        else:
           l=m+1
    return -1
a=[10,20,30,40,50,60,70]
key=70
res=BinarySearch(a,key)
if res!=-1:
    print("Element is found at",res)
else:
    print("Element is not found:")

