
#!reverse a number:1
'''n = int(input("enter a number: "))
result = 0
while n>0:
    digits = n%10
    result =10*result+digits
    n//=10
print(result)'''
#*2
'''n = int(input("enter a number: "))
length = str(n)
for i in range(len(length) -1, -1, -1):
    print(length[i],end = "")'''
    
#!palindrom of a number:2
'''n = int(input("enter a number: "))
copy = n
result = 0
while n>0:
    digits = n%10
    result =10*result+digits
    n//=10
print("palindrom" if result==copy else "not palindrom")'''

#!fabonacci series:3
'''n = int(input("enter a number: "))
a,b = 0,1
for i in range(n+1):
    print(a,end=" ")
    c=a+b
    a=b
    b=c'''
    
#! factorial of number:4
'''n = int(input("enter a number: "))
mul = 1
for i in range(1,n+1):
    mul*=i
print(mul)'''

#!prime number:5
'''n = int(input("enter a number: "))
count = 0
for i in range(1,n+1):
    if n%i==0:
        count+=1   
print("prime" if count==2 else "not prime")'''

#!sum of digits:6
'''n = int(input("enter a number: "))
result = 0
while n>0:
    digits = n%10
    result += digits
    n//=10
print(result)'''

#! count a digits:7
'''n = int(input("enter a number: "))
length = len(str(n))
print(length)'''

#!armstrong number:8
'''n = int(input("enter a number: "))
copy = n
result = 0
sqr = len(str(n))
while n>0:
    digits = n%10
    result =result+digits**sqr
    n//=10
print("arm strong" if result==copy else "not armstrong")'''

#! perfect number:9
'''n = int(input("enter a number: "))
count = 0
for i in range(1,n):
    if n%i==0:
        count+=i 
print(count)  
print("perfect" if count==n else "not perfect")'''

#!reverse a string:10
'''n = input("enter a input: ")
print(n[::-1])'''

#!palindrom check string:11
'''n = input("enter a input: ")
check = n[::-1]
print("palindrom" if n == check else "not palindrom")'''

#!largest element in array:12
'''arr = list(map(int,input().split()))
max = arr[0]
for i in range(len(arr)):
    if arr[i]>max:
        max=arr[i]
print(max)'''
#! second largestest number: 13
'''arr = list(map(int,input().split()))
largest = float("-inf")
small= float("-inf")
for i in range(len(arr)):
    if arr[i]>largest:
        small = largest
        largest=arr[i]
    elif largest>arr[i]>small:
        small = arr[i]
print(small)'''

#!smallest emlement in array:14
'''arr = list(map(int,input().split()))
small = arr[0]
for i in range(len(arr)):
    if arr[i]<small:
        small=arr[i]
print(small)'''

#!sec smallest:15
'''arr = list(map(int,input("enter a number: ").split()))
small = float("+inf")
secsmall= float("+inf")
for i in range(len(arr)):
    if arr[i]<small:
        secsmall=small
        small=arr[i]
    elif small<arr[i]<secsmall:
        secsmall=arr[i]
print(secsmall)'''

#!sum of array:16
'''arr = list(map(int,input().split()))
result = 0
for i in range(len(arr)):
    result= result + arr[i]
print(result)'''

#!count even and odd num: 17
'''n = int(input("enter a number: "))
count_even = 0
count_odd = 0
for i in range(1,n+1):
    if i%2 == 0:
        count_even+=1
    else:
        count_odd+=1
print("even: ",count_even)
print("odd: ",count_odd)'''

#! swap two numbers:18
'''a,b = list(input("enter a numbers: ").split())
a,b=b,a
print(f"a:{a}, b={b}")'''

#! swap two numbers with temp:19
'''a,b = list(input("enter a numbers: ").split())
tem = b
b = a
a = tem
print(f"a:{a}, b={b}")'''

#!count vowels: and costsnt:20
'''n = input("enter a input: ")
count_vowel = 0
count_cons = 0
for i in range(len(n)):
    if n[i] in "aeiou":
        count_vowel+=1
    else:
        count_cons+=1
print(f"vowel: {count_vowel}, constant: {count_cons}")'''

#! remove space from the string:21
'''n = input("enter a input: ")
m=n.replace(" ","")
print(m)'''

#* or
'''n = input("enter a input: ")
result = ""
for i in n:
    if i==" ":
        continue
    print(i,end="")'''
    

#!find the duplicates in arary:22
'''arr = list(map(int,input("enter a number: ").split()))
hashmap =[]
hashmap_dulp = []
for i in arr:
    if i not in  hashmap:
        hashmap.append(i)
    else:
        hashmap_dulp.append(i)
print(set(hashmap_dulp))'''
#*for the string input:
'''arr = list(map(str,input("enter a number: ")))
hashmap =[]
hashmap_dulp = []
for i in arr:
    if i not in  hashmap:
        hashmap.append(i)
    else:
        hashmap_dulp.append(i)
print(set(hashmap_dulp))'''

#!count the frequncy:23
'''arr = list(map(str,input("enter a number: ")))
hashmap ={}
for i in arr:
    if i in  hashmap:
        hashmap[i]+=1
    else:
        hashmap[i]=1
print(hashmap)'''


#! check leap year:24
'''n = int(input("enter a year: "))
print("leaped year" if n%400==0 or (n%4==0 and n%100!=0) else "not leaped" )'''

#!GCD OF TWO NUMBERS (greast common divisior):25
'''a,b = list(map(int,input("enter a number: ").split()))
maxlen = max(a,b)
result = []
for i in range(1,maxlen):
    if a%i==0 and b%i==0:
        result.append(i)
print(max(result))'''

#!lcm of twom number with common multiple:26
'''a,b = list(map(int,input("enter a number: ").split()))
maxlen = max(a,b)
result_a = []
result_b = []
for i in range(1,maxlen+1):
    if a*i>0 and b*i>0:
        result_a.append(a*i)
        result_b.append(b*i)
arr = result_a+result_b
hashmap =[]
hashmap_dulp = []
for i in arr:
    if i not in hashmap:
        hashmap.append(i)
    else:
        hashmap_dulp.append(i)
print(hashmap_dulp[0])'''

#!reverse a array:27 two pointers concepts
'''arr = list(map(int,input("enter a number: ").split()))
left = 0
right = len(arr)-1
while left<right:
    arr[left],arr[right]=arr[right],arr[left]
    left+=1
    right-=1
print(arr)'''

#!merge two arrays:28
'''arr1 = list(map(int,input("enter a number: ").split()))
arr2 = list(map(int,input("enter a number: ").split()))
print(arr1+arr2)'''

#!addition of two arrays:28
'''arr1 = list(map(int,input("enter a number: ").split()))
arr2 = list(map(int,input("enter a number: ").split()))
arr = []
length = max(len(arr1),len(arr2))
for i in range(length):
    if len(arr1)==len(arr2):
        m = arr1[i]+arr2[i]
        arr.append(m)
    elif len(arr1)>len(arr2):
        arr2.append(0)
        m = arr1[i]+arr2[i]
        arr.append(m)
    else:
        arr1.append(0)
        m = arr1[i]+arr2[i]
        arr.append(m)
print(arr)'''

#!check the anagram:29
'''ip = list(map(str,input("enter a number: ")))
ch= list(map(str,input("enter a number: ")))
ip_hashmap ={}
ch_hashmap = {}
for i in ip:
    if i in ip_hashmap:
        ip_hashmap[i]+=1
    else:
        ip_hashmap[i]=1
for i in ch:
    if i in ch_hashmap:
        ch_hashmap[i]+=1
    else:
        ch_hashmap[i]=1
if ip_hashmap==ch_hashmap:
    print("anagram")
else:
    print("not anagram")'''
    
#!count the words in a string:30     
'''n =  list(map(str,input("enter a number: ").split()))
print(len(n))'''

#*with out split
'''n = input("Enter a string: ")
count = 0
for i in range(len(n) - 1):
    if n[i] == " " and n[i + 1] != " ":
        count += 1
if n and n[0] != " ":
    count += 1
print(count)'''

#!ASCII value of a character:31
'''n = input("Enter a string: ")
print(ord(n))'''

#!power of a number:32
#Two integers:2 5
#Output: 32
#Explanation: 2 × 2 × 2 × 2 × 2 = 32
'''a,b = list(map(int,input().split()))
mul = 1
while b>0:
    ot=a*mul
    mul=ot
    b-=1
print(mul)'''

#!check the number is even or odd:33
'''n = int(input("enter a number: "))
n = str(bin(n))
print("even" if n[-1]=="0" else "odd")'''

#!print natural numbers:34
'''n = int(input("enter a number: "))
for i in range(1,n+1):
    print(i,end=" ")'''
    
#!sum of natural numbers:35
'''n = int(input("enter a number: "))
result = 0
for i in range(1,n+1):
    result+=i
print(result)'''

#!check positive or negitive number:36
'''n = int(input("enter a number: "))
print("+ve" if n>0 else "-ve")'''

#!convert celsius to fahrenheit: 37
#!fahrenheit to celsius: 38
#formulas
#celsius to fahrenheit = (tem * 9/5) +32
#fahrenheit to celsius = (tem - 32) * 5/9
'''print("select:1 for: celsius to fahrenheit")
print("select:2 for: fahrenheit to celsius")
sel = int(input("enter a selection number: "))
tem = float(input("enter a temperature: "))
if sel==1:
    print((tem * 9/5) +32,"f")
elif sel==2:
    print((tem - 32) * 5/9,"c")'''
    
#!count the charactures:39
'''ip = input("enter a input: ")
ip=ip.replace(" ","")
count=0
for i in range(len(ip)):
    count+=1
print(count)'''

#!find the mission number: 40
'''tol = int(input("enter len of numbers: "))
arr = list(map(int,input("enter a numbers:").split()))
length = max(arr)
if tol == len(arr):
    for i in range(length):
        if i not in arr:
            print(i,end=" ")
else:
    print("invalid match")'''
    
#!find the sorted array:41
'''arr = list(map(int,input("enter a number: ").split()))
copy = sorted(arr)
for i in range(len(arr)-1):
    if arr[i]>arr[i+1]:
        print("not sorted")
        break
else:
    print("sorted")'''
    
#!find idex of an element in an array:42
'''arr = list(map(int,input("enter a number: ").split()))
element = int(input("enter the element to find: "))
for i in range(len(arr)):
    if arr[i]==element:
        print(i)
        break
else:
    print("element not found")'''
    
#!remove duolicate elements from an array:43
'''arr = list(map(int,input("enter a number: ").split()))
hashmap =[]
for i in arr:
    if i not in hashmap:
        hashmap.append(i)
print(hashmap)'''

#!print multiplication table:44
'''n = int(input("enter a number: "))
for i in range(1,13):
    print(n,"*",i,"=",n*i)'''
    
#!count vowels: and costsnt:45
'''n = input("enter a input: ")
count_vowel = 0
count_cons = 0
for i in range(len(n)):
    if n[i] in "aeiou":
        count_vowel+=1
    else:
        count_cons+=1
print(f"vowel: {count_vowel}, constant: {count_cons}")'''
    
#!find the average of an array:46
'''arr = list(map(int,input("enter a number: ").split()))
total = sum(arr)
average = total/len(arr)
print("Average:", average)'''

#!Linear Search in Python:47
#Linear Search is the simplest searching algorithm. It checks each element of an array one by one until it finds the target element.
#?Linear search = check every element sequentially until the target is found.
#*question : given an array then given a target element find the index of that element in an array.
'''arr = list(map(int,input("enter a numbers:").split()))
target = int(input("enter a target: "))
for i in range(len(arr)):
    if arr[i]==target:
        print("target found: ",i)
        break
else:
    print("target not found")'''
    
#!Binary Search in Python:48
#Binary Search is a searching algorithm that finds an element by repeatedly dividing a sorted array into two halves.
#Important: Binary search works correctly only when the array is sorted.
#? question given a array and target we need to print the index
'''arr = list(map(int,input("enter a numbers:").split()))
arr= sorted(arr)
target = int(input("enter a target: "))
low = 0
high = len(arr)-1
while low<=high:
    mid = (low+high)//2
    
    if arr[mid]==target:
        print("target found: ",mid)
        break
    elif arr[mid]<target:
        low = mid+1
    else:
        high=mid-1
else:
    print("not found")'''
    
#!Bubble Sort in Python : 49
#Bubble Sort is a simple sorting algorithm that repeatedly compares adjacent elements and swaps them if they are in the wrong order.
'''arr = list(map(int,input("enter a numbers:").split()))
n = len(arr)
for i in range(n):
    for j in range(0, n-i-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
print("Sorted array is:", arr)'''

'''def countOddDigit(n):
  odd=0
  while n>0:
    dig=n%10
    if dig%2!=0:
      odd+=1
      
    n//=10
  print(odd)
countOddDigit(15)
'''

'''def largeOddNum(n):
    
    if n[0] == "0":
        n = n[1:]
    n=int(n)
    copy = n
    while n>0:
        digits = n%10
        if digits%2==0:
            n//=10
        else:
            return str(n)
            break
n = input("enter: ")
print(largeOddNum(n))'''


'''strs = ["flowers" , "flow" , "fly", "flight" ]
res = ""
for i in range(len(str[0])):
    for s in strs:
        if i == len(s) or s[i]!=strs[0][i]:
            print(res)
    res += strs[0][i]'''
'''
strs = ["flowers" , "flow" , "fly", "flight" ]
res=""
for i in range(len(strs[0])):
    for s in strs:
        if i == len(s) or s[i]!=strs[0][i]:
            print(res)
    res += strs[0][i]'''
    
s=input("enter: ")
t = input("enter: ")
res_s={}
res_t={}
le_s=[]
le_t=[]
for i in s:
    if i in res_s:
        res_s[i]+=1
    else:
        res_s[i]=1
for j in t:
    if j in res_t:
        res_t[j]+=1
    else:
        res_t[j]=1
le_s.append(res_s.keys())
le_t.append(res_t.keys())
print(str(le_s))
print(str(le_t))
le_s == le_t

print(res_t)
print(res_s)