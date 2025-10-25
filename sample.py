''' Concatenation'''

# print("Good morning")
# a=input("Enter your name")
# print("hello Miss.",a)

'''Addition'''
# a=int(input())
# b=int(input())
# c=a+b
# print(c)

'''Even or odd'''
# a=int(input())
# if a%2==0 :
#      print("even")  
# else: 
#      print("odd")
 
'''largest number'''
# a=int(input())
# b=int(input())
# c=int(input())
# if a>b && c>b:
#     print(a)
''' sum of natural numbers'''
# n=int(input("enter the value of n:"))
# fact=1
# for i in range(1,n+1):
#     fact*=i
# print("factorial of n:",fact)

'''Find sum of individual digits of given number'''
# n=int(input("Enter the n value:"))
# s=0
# while n>0:
#     r=n%10
#     s+=r
#     n=n//10
# print(s)

''' reversen of a given number'''

n=int(input("Enter the n value:"))
rev=0
while n>0:
    r=n%10
    rev=rev*10+r
    n=n//10
print(rev)