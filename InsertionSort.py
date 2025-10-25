def insertionSort(a,n):
    for i in range(1,n):
        temp=a[i]
        j=i-1
        while j>=0 and temp<a[j]:
            a[j+1]=a[j]
            j-=1
        a[j+1]=temp

a=[8,6,2,7,4,11,95,6,48,23,47,1,58,69,42,77]
print("Before Insertion Sort : ",a)
insertionSort(a,len(a))
print("After Insertion sort:",a)