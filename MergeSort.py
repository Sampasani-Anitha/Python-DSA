def MergeSort(a,s,e):
    if s<e:
        m=(s+e)//2
        MergeSort(a,s,m)
        MergeSort(a,m+1,e)
        Merge(a,s,m,e)
def Merge(a,s,m,e):
    l1=a[s:m+1]
    l2=a[m+1:e+1]
    i=j=0
    k=s
    while i<len(l1)and j<len(l2):
        if l1[i]<l2[j]:
            a[k]=l1[i]
            i+=1
            k+=1
        elif l2[j]<l1[i]:
            a[k]=l2[j]
            j+=1
            k+=1
        while i<len(l1):
            a[k]=l1[i]
            i+=1
            k+=1
        while j<len(l2):
            a[k]=l2[j]
            j+=1
            k+=1
a=[8,2,7,4,11,95,6,48,23,47,1,58,69,42,77]
print("Before Merge Sort : ",a)
MergeSort(a,0,len(a))
print("After merge sort:",a)





