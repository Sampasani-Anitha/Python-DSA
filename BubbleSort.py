def bubblesort(a,n):
    for i in range(n):
        for j  in range(n-i-1):
            if a[j]>a[j+1]:
                a[j],a[j+1]=a[j+1],a[j]
a=[8,6,2,7,4,11,95,6,48,23,47,1,58,69,42,77]
print("Before Sort : ",a)
bubblesort(a,len(a))
print("After sort:",a,len(a))