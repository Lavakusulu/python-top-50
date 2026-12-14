#reverse a string
'''method-1'''
'''strings=input("enter a your input: ")
print(strings[::-1])'''
'''method-2'''
'''strings=input("enter a your input: ")
rev=""
for i in range(len(strings) -1,-1,-1):
    rev=rev+strings[i]
print(rev)'''
'''method-3'''
'''strings=input("enter a your input: ")
print("".join(reversed(strings)))'''
#best int input interview answer
'''num = int(input("enter a number: "))
sign = -1 if num<0 else 1
num = abs(num)
result = 0
while num>0:
    digits = num%10
    result = result*10+digits
    num = num//10
print(sign*result)
'''

#rev for s list input
'''method 1'''
'''num = list(input("enter a input: "))
num.reverse()
print(num)'''
'''method 2'''
'''num = list(input("enter a input: "))
print(num[::-1])'''
'''method 3'''
'''num = list(input("enter a input: "))
rev=[]
for i in range(len(num) -1,-1,-1):
    rev.append(num[i])
print(rev)'''

#palondrome
'''method 1 '''
'''ip = input("enter a user input: ")
new_ip=""
for i in ip:
    if i != " ":
        new_ip=new_ip+i
        check=new_ip[::-1]
if new_ip == check:
    print("Palindrome")
else:
    print("Not palindrome")'''
'''method 2'''
"""ip = input("enter a user input: ")
ip = ip.replace(" ","")
check=ip[::-1]
if ip==check:
    print("Palindrome")
else:
    print("Not palindrome")"""
    
#fibonacci series
'''num = int(input("enter a num: "))
a = 0
b = 1
for i in range(num):
    print(a, end="")
    c=a+b
    a=b
    b=c'''
    
#factorial number
'''num = int(input("enter a number; "))
count = 1
for i in range(num+1):
    if i ==0:
        continue
    else:
        count = count*i
print(count)'''

'''def factorial(n):
    if n == 0:
        return 1
    else:
        return n*factorial(n-1)
        
n = int(input("enter a number: "))
print(factorial(n))'''
#prime number
'''n = int(input("enter a number: "))
count = 0
for i in range(1,n+1):
    if n%i==0:
        count+=1
if count ==2:
    print("prime")
else:
    print("Not prime")'''
    
'''n = int(input("enter a number: "))
if n<1:
    print("not prime")
else:
    flag=True
    for i in range(2,n):
        if n%i==0:
            flag=False
if flag:
    print("prime")
else:
    print("not prime")'''