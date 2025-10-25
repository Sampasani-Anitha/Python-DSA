def selection(a,n):
    for i in range(n):
        small=i
        j=i+1
        for j in range(j,n):
            if a[j]<a[small]:
                small=j
        a[i],a[small]=a[small],a[i]

a=[8,6,2,7,4,11,95,6,48,23,47,1,58,69,42,77]
print("Before Sort : ",a)
selection(a,len(a))
print("After sort:",a)