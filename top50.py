
#!1
'''Problem: Reverse a Number
!Problem Statement:-
Given an integer N, reverse its digits and print the reversed number.
If the number is positive, print its reverse.
If the number is negative, preserve the negative sign after reversing the digits.
Ignore any leading zeros in the reversed number.
!Input Format:-
A single integer N.
!Output Format:-
Print the reversed integer.
!Constraints
-10^9 ≤ N ≤ 10^9
!Test Case 1
Input
12345
Output
54321
!Test Case 2
Input
1000
Output
1
!Test Case 3
Input
-4567
Output
-7654'''

#!1.REVERSE A NUMBER :-
num = int(input("enter a number:- "))
rev = 0
while num>0:
    result=num%10
    rev = rev*10+result #no need to use
    num=num//10
print(f"the final result:- {rev}") #also print(result,end="")
    
'''--------------2nd METHOD------------------''' 
n = input()
print(n[::-1]) #use for both character and number

'''--------------3rd METHOD------------------''' 
num = list(input("enter a  number:- "))
num.reverse()
print("".join(num))
'''----------------4th METHOD------------------'''
#use to rev a negitive number also
num = int(input("enter a number:"))
sign = -1 if num<0 else 1
num = abs(num)
rev = 0
while num>0:
    t1=num%10
    rev=rev*10+t1
    num = num//10
print(sign*rev)

#!2
'''*Problem: Check Whether a String is a Palindrome
*Problem Statement
Given a string S, determine whether it is a palindrome.
A string is called a palindrome if it reads the same forward and backward after removing all spaces. The comparison is case-sensitive unless stated otherwise
Print "Palindrome" if the string is a palindrome; otherwise, print "Not Palindrome".
*Input Format
A single string S.
*Output Format
Print Palindrome if the string is a palindrome.
Print Not Palindrome otherwise.
*Constraints
1 ≤ Length of S ≤ 1000
Test Cases
*Test Case 1
Input
madam
Output
Palindrome
*Test Case 2
Input
nurses run
Output
Palindrome
*Test Case 3
Input
101
Output
Palindrome
*Test Case 4
Input
hello world
Output
Not Palindrome'''
'''--------------1st METHOD------------------'''
ip = input("enter a input:-")
ip = ip.replace(" ","")
check = ip[::-1]
if ip == check:
    print("Palindrome")
else:
    print("Not Palindrome")
    
'''--------------2nd METHOD------------------'''

ip = input("enter a input:-")
new=""
for i in ip:
    if i !=" ":
        new=new+i
check = new[::-1]

if new == check:
    print("Palindrome")
else:
    print("Not Palindrome")
    
   
#!3 
"""!Problem: Fibonacci Series
!Problem Statement
Given a positive integer N, print the first N terms of the Fibonacci series.
The Fibonacci series is a sequence in which each number is the sum of the two preceding numbers. The first two terms are 0 and 1.
!Input Format
A single integer N.
!Output Format
Print the first N Fibonacci numbers separated by spaces.
!Constraints
1 ≤ N ≤ 100
!Example
!Input
5
Output
 
Explanation
The first five Fibonacci numbers are:
0
1
1 (0 + 1)
2 (1 + 1)
3 (1 + 2)
!Test Cases
Test Case 1
Input
1
Output
0
Test Case 2
Input
2
Output
0 1"""
'''--------------1st METHOD------------------'''
num = int(input('enter a number: '))
a = 0
b = 1
for i in range(num):
    print(a, end=" ")
    a = b
    c= a+b
    #a,b = b,a+b 
    
#!4
"""Problem: Factorial of a Number
Problem Statement
Given a non-negative integer N, find and print its factorial.
The factorial of a number N is the product of all positive integers from 1 to N.
It is denoted by N!.
For example:
5! = 5 × 4 × 3 × 2 × 1 = 120
0! = 1
Input Format
A single integer N.
Output Format
Print the factorial of N.
Constraints
0 ≤ N ≤ 20
Test Cases
Test Case 1
Input
5
Output
120
Test Case 2
Input
0
Output
1
Test Case 3
Input
1
Output
1
Test Case 4
Input
6
Output
720"""
'''--------------1st METHOD------------------'''
n = int(input("enter a number: "))
count=1
for i in range(n+1):# for i in range(0,n+1):
    if i == 0: #print(count*=i)
        continue
    else:
        count*=i
print(count)

'''--------------2nd METHOD------------------'''
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n+-1)

n = int(input("enter a number: "))
print(factorial(n))

#!5
"""Problem: Check Whether a Number is Prime
Problem Statement
Given a positive integer N, determine whether it is a prime number.
A prime number is a number greater than 1 that has exactly two factors: 1 and itself.
Print "Prime" if the number is prime; otherwise, print "Not Prime".
Input Format
A single integer N.
Output Format
Print Prime if the number is prime.
Print Not Prime otherwise.
Constraints
2 ≤ N ≤ 10^9
Test Cases
Input	Output
2	Prime
3	Prime
4	Not Prime
5	Prime
9	Not Prime
17	Prime
25	Not Prime"""
'''--------------1st METHOD------------------'''
n = int(input("enter a number: "))
count=0
for i in range(1,n+1):
    if n%i==0:
        count+=1
if count == 2:
    print("Prime")
else:
    print("Not Prime")
    
"""--------------2nd METHOD------------------"""
n = int(input("Enter a number: "))
if n<=1:
    print("Not prime")
else:
    flag=True
    for  i in range(2,n):
        if n%i==0:
            flag=False
if flag:
    print("prime")
else:
    print("not prime")
    
#!6
"""Problem: Sum of Digits
!Problem Statement
Given a non-negative integer N, find and print the sum of its digits.
For example, if the input number is 1234, the sum of its digits is:
1 + 2 + 3 + 4 = 10
!Input Format
A single integer N.
!Output Format
Print the sum of the digits of N.
!Constraints
0 ≤ N ≤ 10^18
!Example
!Input
12345
!Output
15
!Explanation
1 + 2 + 3 + 4 + 5 = 15
Test Cases
Test Case 1
Input
123
Output
6
Test Case 2
Input
4567
Output
22
Test Case 3
Input
999
Output
27"""
'''--------------1st METHOD------------------'''
num=int(input("enter a number: "))
sign=-1 if num<0 else 1
num=abs(num)
count=0
while num>0:
    d=num%10
    count=count+d
    num=num//10
print(sign*count)

'''--------------2nd METHOD------------------'''

num=list(map(int,input("enter a number: ").split()))
result=num[0]
for i in num[1:]:
    result=result+i
print(result)

'''--------------3rd METHOD------------------'''
num=list(map(int,input("enter a number: ")))
print(sum(num))

#!7
"""Problem: Count the Digits of a Number
!Problem Statement
Given a non-negative integer N, count and print the total number of digits present in the number.
Input Format
A single integer N.
Output Format
Print a single integer representing the number of digits in N.
Constraints
0 ≤ N ≤ 10^18
Example
Input
12345
Output
5
Explanation
The number 12345 contains 5 digits.
!Test Cases
Test Case 1
Input
7
Output
1
Test Case 2
Input
123
Output
3
Test Case 3
Input
1000
Output
4
Test Case 4
Input
987654321
Output
9"""
'''--------------1st METHOD------------------'''
 #count the digits
num = list(input("enter a number:"))
count=0
for i in range(len(num)):
    count+=1
print(count)
'''--------------2nd METHOD------------------'''
num = int(input("enter a number:"))
num=abs(num)
if num == 0:
    print('1')
else:
    count=0
    while num>0:
        d=num%10
        count+=1
        num=num//10
    print(count)
    
    
#!8
'''Armstrong Number – Problem Statement
Problem:
Write a Python program to check whether a given number is an Armstrong number or not.
An Armstrong number is a number that is equal to the sum of its digits, where each digit is raised to the power of the total number of digits.
Examples
Example 1
Input:
153
Output:
153 is an Armstrong number.
Explanation:
Number of digits = 3
13+53+33=1+125+27=153
Example 2
Input:
9474
Output:
9474 is an Armstrong number.
Explanation:
Number of digits = 4
94+44+74+44=6561+256+2401+256=9474
Example 3
Input:
123
Output:
123 is not an Armstrong number.
Constraints
0 <= N <= 10^9
Your Task
Read an integer N from the user and determine whether it is an Armstrong number. Print:

"Armstrong Number" if it is an Armstrong number.
"Not an Armstrong Number" otherwise.'''

#code:

#Armstrong number
n = int(input("enter a number to check armstrong or not: "))
copy = n
rev = 0
sqr = n%10
while n > 0:
    digit = n%10
    rev = rev+digit**sqr
    n=n//10

if rev == copy:
    print("armstrong number")
else:
    print("not")
    
    
    
#!9
'''Perfect Number – Problem Statement
Problem:
Write a Python program to check whether a given number is a Perfect Number or not.
A Perfect Number is a positive integer that is equal to the sum of its proper divisors (excluding the number itself).
Example 1
Input:
6
Output:
6 is a Perfect Number.
Explanation:
Proper divisors of 6 are:
1
2
3
Their sum is:1 + 2 + 3 = 6
Since the sum equals the number itself, 6 is a Perfect Number.
Example 2
Input:
28
Output:
28 is a Perfect Number.

| Input | Output               |
| ----- | -------------------- |
| 6     | Perfect Number       |
| 28    | Perfect Number       |
| 496   | Perfect Number       |
| 8128  | Perfect Number       |
| 10    | Not a Perfect Number |
| 12    | Not a Perfect Number |
'''

#code:
#perfect number
n = int(input("enter a number:"))
rev = 0
count = 0
for i in range(1,n):
    if n%i==0:
        count += i
if count==n:
    print("perfect number")
else:
    print("not")

#!10 
'''_______10th question reverse a string_________'''
ip = input("enter a string: ")
print(ip[::-1])

#without rev function
n = input("enter a input: ")
rev = ""
for i in range(len(n) -1, -1, -1):
    rev  = rev+n[i]
print(rev)


#! 11
"""_____________________palindrome of string____________________"""
#code:

n = input("enter a input: ")
copy = n
rev = ""
for i in range(len(n) -1, -1, -1):
    rev  = rev+n[i]
if rev ==copy:
    print("palindrom")
else:
    print("not")
    
#! 12
'''_______largest number in array_______'''

#code: method1 
arr = list(map(int,input("enter a number: ").split()))
largest = arr[0]
for num in arr:
    if num>largest:
        largest=num
print(largest)

#method 2 
arr = list(map(int,input("enter a number:").split()))
arr.sort()
print(arr[-1])

#method 3
arr = list(map(int,input("enter a number:").split()))
print(max(arr))

#! 13
'''_______smallest number in array_______'''
arr = list(map(int,input("enter a number: ").split()))
smallest = arr[0]
for num in arr:
    if num<smallest:
        smallest = num
print(smallest)

#mehod2
arr = list(map(int,input("enter a number:").split()))
print(min(arr))

#! 14
'''_______second largest number in array_______'''
arr  = list(map(int, input("enter a number: ").split()))
largest = float("-inf")
smallest = float("-inf")
for num in arr:
    if num>largest:
        smallest = largest
        largest=num
    elif largest>num>smallest:
        smallest = num
print(smallest)


arr  = list(map(int, input("enter a number: ").split()))
smallest = float("inf")
small = float("inf")
for num in arr:
    if num<smallest:
        small = smallest
        smallest=num
    elif smallest<num<small:
        small = num        
print(small)
#! 15
'''_______sum of array_______'''
arr = list(map(int, input("enter a number: ").split()))
total = 0
for num in arr:
    total += num
print(total)

#! 16,17
'''_______count even numbers _______'''
'''_______count odd numbers _______'''
arr = list(map(int, input("enter a number: ").split()))
odd_count=0
even_count=0
for num in arr:
    if num%2==0:
        even_count+=1
    else:
        odd_count+=1
print(f"Even numbers: {even_count}, odd numbers: {odd_count}")

#! 18
'''_______swap two numbers _______'''
a,b =input("enter: ").split()
temp=b
b=a
a=temp
print(f"a: {a}, b: {b}")
#! 19
'''_______swap two num with out temp _______'''
a,b =input("enter: ").split()
a,b=b,a
print(a,b)

#!20
'''_______count frequency _______'''
n = input("enter a number: ")
result= {}
for i in n:
    if i in result:
        result[i]+=1
    else:
        result[i]=1
print(result)

# of numbers
n = list(map(int, input("enter a number: ").split()))
result= {}
for i in n:
    if i in result:
        result[i]+=1
    else:
        result[i]=1
print(result)

#!21
'''count characters of string'''
n = input("enter a number: ")
count = 0
for i in n:
    if i in " ":
        continue
    count += len(i)
print(count)

#!22
'''_______count words of array _______'''
n = list(map(str, input("enter a number: ").split()))
result= {}
for i in n:
    if i in result:
        result[i]+=1
    else:
        result[i]=1
print(result)

#!23,24
'''_______count vowels _______'''
'''_______count consonants _______'''
n = input("enter a number: ")
vowel_count=0
constant_count=0
for i in n:
    if i in "A,E,I,O,U,a,e,i,o,u":
        vowel_count+=1
    else:
        constant_count+=1
print(f"vowels: {vowel_count}, constants: {constant_count}")

#!25
'''_______remove spaces from string _______'''
n = input("enter a number: ")
count = 0
for i in n:
    if i in " ":
        continue
    print(i,end="")
    
#merhod 2
n = input("enter a number: ")
print(n.replace(" ",""))
#or 
print("".join(n.split()))

#!26
'''_______find duplicates in array _______'''
arr = list(map(int, input("enter a number: ").split()))
result = {}
for i in arr:
    if i in result:
        result[i]+=1
        if result[i]==2:
            print(i,end=" ")
        continue
    result[i]=1
    
#!27
'''_______reverse a array _______'''
arr = list(map(int,input("enter a mumber: ").split()))
print(arr[::-1])

#2
arr = list(map(int,input("enter a mumber: ").split()))
for i in range(len(arr) -1, -1, -1):
    print(arr[i],end=" ")

#3
arr = list(map(int,input("enter a mumber: ").split()))
left = 0
right = len(arr)-1
while left<right:
    arr[left],arr[right] = arr[right],arr[left]
    left+=1
    right-=1
print(arr)


#!28
'''_______merge a two array _______'''
arr1 = list(map(int,input("enter a number: ").split()))
arr2 = list(map(int,input("enter a number: ").split()))
merged = arr1 + arr2
print(merged)

#or

'''addition a two array'''
arr1 = list(map(int,input("enter a number: ").split()))
arr2 = list(map(int,input("enter a number: ").split()))
result = []
length = max(len(arr1), len(arr2))
for i in range(length):
    if i<len(arr1) and i<len(arr2):
        result.append(arr1[i]+arr2[i])
    elif i<len(arr1):
        result.append(arr1[i]+arr2[i])
    else:
        result.append(arr1[i]+arr2[i])
        
print(result)

#!29
'''---check even or odd number---'''
num = int(input("enter a number: "))
#print("even" if num%2==0 else "odd")
num = bin(num)
print("even" if num[-1]=="0" else "odd")

#!30
''''_____print natural numbers_____'''
n = int(input("enter a number: "))
for i in range(1,n+1):
    print(i,end=" ")
    
#or print n natural even numbers
n = int(input("enter a number: "))
for i in range(2,n+1,2):
    print(i,end=" ")
    
#!31
''''_____sum of natural numbers_____'''
n = int(input("enter a number: "))
result = 0
for i in range(1,n+1):
    result+=i
print(result)

#!32
''''_____check +ve or -ve numbers_____'''
n = int(input("enter a number: "))
print("positive" if n>=0 else "negitive")

#!33
''''_____check anagram_____'''
Input = input("enter a first input: ")
check = input("enter a second input to check: ")
result_ip={}
result_ch={}
for i in Input:
    if i in result_ip:
        result_ip[i]+=1
    else:
        result_ip[i]=1
for j in check:
    if j in result_ch:
        result_ch[j]+=1
        
    else:
        result_ch[j]=1
if len(Input)!=len(check):
    print("not anagram")
elif result_ip == result_ch:
    print("anagram")
else:
    print("not anagram")
    

#!34
'''_____power of a number_____'''
num,exp = map(int,input("enter a number: ").split())
result = 1
for i in range(exp):
   result = result*num
print(result)

#!35
'''---ASCII Value---'''
letter = input("enter a letter: ")
print(ord(letter))