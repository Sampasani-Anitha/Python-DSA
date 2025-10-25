# a=[10,20,30,40,60]
# b=list()
# print(a)
# b.append(1)
# b.append(3)
# print(len(a))
# b.insert(1,3)
# a.extend(b)

# print(b)
# print(a)

''' intersection '''
# a=[1,2,3,4,5,6]
# b=[2,3,4,7,8,9]
# l=list()
# for i in range(len(a)):
#     if a[i] in b:
#       l.append(a[i])
# print(l)

a=[1,2,3,4,5,6]
b=[2,3,4,7,8,9]
l=list()
for i in range(len(a)):
    for j in range(len(b)):
        if a[i]==b[i]:
            l.append(a[i])
        print(l)