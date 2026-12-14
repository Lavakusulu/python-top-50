#sum of number leet code 1
'''nums = list(map(int,input("enter:").split()))
target=int(input("target: "))
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i]+nums[j]==target:
            print(i,j)'''
        
# optimize code:          
'''            
num = list(map(int,input("enter a num: ").split()))
target = int(input("enter a target:"))
hash_tag = {}
for i in range(len(num)):
    if target-num[i] in hash_tag:
        print(hash_tag[target-num[i]],i)
    hash_tag[num[i]]=i'''
    
# reverse a integer leetcode 7  
'''x = int(input("enter: "))
copy = x
x=abs(x)
sign= -1 if copy<0 else 1
result = 0
while x>0:
    digits = x%10
    result = result*10+digits
    x//=10
result = sign*result
if result<-2**31 or result>2*31-1:
    print("0")
print(result)'''


#217. Contains Duplicate
'''nums = list(map(int,input("enter a number: ").split()))
result = set()
for i in nums:
    if i in result:
        print("true")
        break
    result.add(i)
else:   
    print("false")'''
    

#242. Valid Anagram
'''s= input("enter: ")
t= input("enter: ")
result_s = {}
result_t = {}
for i in s:
    if i in result_s:
        result_s[i]+=1
    else:
        result_s[i]=1
for j in t:
    if j in result_t:
        result_t[j]+=1
    else:
        result_t[j]=1
if result_s==result_t:
    print("anagram")
else:
    print("not anagram")'''
    
    
#268. Missing Number
'''num = list(map(int,input("enter a num: ").split()))
length = len(num)
result=[]
for i in range(length+1):
    result.append(i)
n = sum(num)
m = sum(result)
print(n-m)'''

#to print all missing numbers
'''nums = list(map(int, input("Enter numbers: ").split()))
nums.sort()
missing = []
for i in range(nums[0], nums[-1] + 1):
    if i not in nums:
        missing.append(i)
print("Missing numbers:", missing)'''

#283. Move Zeroes
nums = list(map(int, input("Enter numbers: ").split()))
result_z = []
result = []
for i in nums:
    if i==0:
        result_z.append(i)
    else:
        result.append(i)
        
print(result+result_z)


#344. Reverse String
'''s = list(input("enter: "))
left = 0
right=len(s)-1
while left<right:
    s[left], s[right] = s[right], s[left]
    left+=1
    right-=1
print(s)'''


#harkerank
'''n = int(input())
arr = map(int, input().split())
arr =sorted(arr)
m=set(arr)
print(list(m)[-2])'''

#palindrom-9
'''x = int(input("enter: "))
copy = x
result=0
while x>0:
    d = x%10
    result=result*10+d
    x//=10

if copy == result:
    print("true")
else:
    print("false")'''
    
    
#LeetCode 20 — Valid Parentheses


    
'''n = input("enter: ")
stack = []
for i in n:
    if i == "[":
        stack.append("]")
    elif i == "{":
        stack.append("}")
    elif i == "(":
        stack.append(")")
    else:
        if len(stack)==0:
            print("false")
            break
        top = stack.pop()
        if top!=i:
            print("false")
            break
if len(stack)==0:
    print("true")
else:
    print("false")'''