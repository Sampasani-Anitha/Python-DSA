# 1.
# n=int(input())
# a=list(map(int,input().split()))
# answer=[]
# product=1
# for i in range(n):
#     product=product*a[i]
# for i in range(n):
#     answer.append(product//a[i])
# print(answer)

'''2)an array nums, move all zeroes to the end of it while maintaining the relative order 
 of the non zero elements.Note that you'''
'''Using Remove method'''
# n=int(input())
# a=list(map(int,input().split()))
# for i in range(n):
#     if a[i]==0:
#         a.remove(a[i])
#         a.append(0)
        
# print(a)
''' Using Pop method'''
# n = int(input())
# a = list(map(int, input().split()))
# i = 0  
# while i < n:
#     if a[i] == 0:
#         a.pop(i)       
#         a.append(0)     
#         n-= 1      
#     else:
#         i += 1
# print(a)

'''3) '''
# n=int(input())
# a=list(map(int,input().split()))
# minimum=min(a)
# maximum=0
# print(a)
# print("minimum price:",minimum)
# for i in range(a.index(minimum),len(a)):
#     if a[i]>maximum:
#         maximum=a[i]
# print("Maximum price is:",maximum)
# print("profit is :",maximum-minimum)

''' 4)'''
n=int(input())
a=list(map(int,input().split()))
target=int(input())
for i in range(n):
    for j in range(i+1,n):
        if a[i]+a[j]==target:
            print(i,j)
