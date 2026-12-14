# for reading input from input.txt and writing output to output.txt
import sys
sys.stdin = open('input.txt', 'r');
sys.stdout = open('output.txt', 'w');

# ! red
# ? blue
# * green

#!concepts we covered:time complexity, space complexity, hashing (collision handling),
#!two pointers, sliding window (fixed size and variable size),
# !greedy, recursion, backtracking, permutation, combination
# ! __________________________________________________________DAY 1 [27/07/2026]__________________________________________________________
#*sum of digits
'''n = int(input("enter a number:" ))
count = 0
while n>0:
    d = n%10
    count = count+d
    n = n//10
print(count)'''

#? class concept
'''n = int(input("enter a number:" ))
sum = 0
for i in str(n):
    sum += int(i)
print(sum)'''

#*remove the duplicate numbers from the list
'''num = list(map(int,input("enter a number: ").split()))
print(set(num))'''
#*print ovels first then remaining consonants
#!____________method 1_________________
'''n = input("enter a input: ")
strings = "aeiou"
ovel_count = ""
con_count = ""
for i in n:
    if i in strings:
        ovel_count = ovel_count + i 
for i in n:
    if i not in strings:
        con_count = con_count + i
print(ovel_count + con_count)'''
#!____________method 2_________________

'''n = input("enter a input: ")
strings = "aeiou"
ovel_count = ""
con_count = ""
for i in n:
    if i in strings:
        ovel_count = ovel_count + i 

    elif i not in strings:
        con_count = con_count + i
print(ovel_count + con_count)'''

#!____________method" 3_________________
'''n = input("enter a input: ")
strings = "aeiou"
ovel_count = ""
con_count = ""
for i in n:
    if i in strings:
        ovel_count = ovel_count + i 
        continue
    con_count = con_count + i
print(ovel_count + con_count)'''


#*time complexity and space complexity
"""
Time Complexities
Definition:

Time Complexity is the measure of how the execution time of an algorithm grows as the size of the input (n) increases.

| Complexity     | Name         | Example                          |
| -------------- | ------------ | -------------------------------- |
| **O(1)**       | Constant     | Accessing a list element         |
| **O(log n)**   | Logarithmic  | Binary Search                    |
| **O(n)**       | Linear       | Traversing a list                |
| **O(n log n)** | Linearithmic | Merge Sort, Heap Sort            |
| **O(n²)**      | Quadratic    | Nested loops                     |
| **O(2ⁿ)**      | Exponential  | Recursive Fibonacci              |
| **O(n!)**      | Factorial    | Traveling Salesman (Brute Force) |
   
Space complexity

Definition:

Space Complexity is the measure of how much extra memory an algorithm requires as the size of the input (n) increases.

| Code Pattern                         | Space Complexity |
| ------------------------------------ | ---------------- |
| Single variable                      | O(1)             |
| Loop with no extra list              | O(1)             |
| Create a new list of size `n`        | O(n)             |
| Dictionary for frequencies           | O(n)             |
| Set for visited elements             | O(n)             |
| Binary search (iterative)            | O(1)             |
| Binary search (recursive)            | O(log n)         |
| Merge sort                           | O(n)             |
| Quick sort (average recursion stack) | O(log n)         |
| Bubble sort                          | O(1)             |
   
     
"""


#!HASHING concept: is the process of mapping data to a fixed-size value (hash) using a hash function. It allows for efficient data retrieval and storage by providing a unique identifier for each piece of data. Hashing is commonly used in data structures like hash tables, where it enables fast access to values based on their keys.
#*'''------DICTONARY FOR COUNT THE NUMBER FREQUENCIES------'''
'''num = list(map(int,input("enter a number: ").split()))
hash_map={}
for i in num:
    if i in hash_map:
        hash_map[i]+=1
        continue
    hash_map[i]=1
    
print(hash_map)'''

#*'''------DICTONARY FOR COUNT THE CHARACTER FREQUENCIES------'''
'''
CHAR = input("ENTER A INPUT:")
hash_map={}
for i in CHAR:
    if i in hash_map:
        hash_map[i]+=1
        continue
    hash_map[i]=1
    
print(hash_map)
'''

#*leetcode 242: valid anagram
'''S = input("entera input: ")
T = input("entera input: ")

count = {}
COUNT = {}
for i in S:
    if i in count:
        count[i]+=1
        continue 
    count[i]=1
for i in T:
    if i in COUNT:
        COUNT[i]+=1
        continue 
    COUNT[i]=1
    
if count == COUNT:
    print("true")
else:
    print("false")'''
    
    
#* hashing concept ,leetcode 49: group anagrams
'''Input: strs = ["eat","tea","tan","ate","nat","bat"]
Output: [["bat"],["nat","tan"],["ate","eat","tea"]]'''
 
'''strs = list(map(str,input("enter a input: ").split()))
hash_tag={}
for i in strs:
    temp = "".join(sorted(i))
    if temp in hash_tag:
        hash_tag[temp].append(i)
    else:
        hash_tag[temp]=[str(i)]
print(list(hash_tag.values()))'''
        
        
#*input: nums = [4,3,2,4,5,4,3,2,1]    output: 4  (because 4 is more repeating number)

'''num = list(map(int,input("entera a number: ").split()))       
hash_tag = {}

for num in num:
    if num in hash_tag:
        hash_tag[num]+=1
        continue
    hash_tag[num]=1
print(max(hash_tag,key=hash_tag.get))'''
    
#!whith count
'''num = list(map(int,input("entera a number: ").split()))       
max_value = 0
for i in num:
    if num.count(i) > max_value:
        max_value = num.count(i)
        max_num = i
        print(max_num)
'''



#*! method 2 in class:




# ! __________________________________________________________DAY 2 [28/07/2026]__________________________________________________________
# * leetcode 1 : two sum
'''num = list(map(int,input("enter a num: ").split()))
target = int(input("enter a target:"))
for i in range(len(num)):
    for j in range(i+1,len(num)):
        if num[i]+num[j]==target:
            print(i,j)
time complexity: O(n^2)
space complexity: O(1)
'''
            
#? optimised solution using hashing
'''num = list(map(int,input("enter a num: ").split()))
target = int(input("enter a target:"))
hash_tag = {}
for i in range(len(num)):
    if target-num[i] in hash_tag:
        print(hash_tag[target-num[i]],i)
    hash_tag[num[i]]=i'''
''' 
time complexity: O(n)
space complexity: O(n)'''
    
#! note : set and dict are unorder there are not use indexing there are direct maped by call then. so  we use set and dict to reduce the time complixity
#* leetcode 217: contains duplicate
'''num = list(map(int,input("enter a num: ").split()))
tem = []
for i in num:
    if i in tem:
        print("true")
        break
    tem.append(i)
else:
    print("false")
    
time complexity: O(n^2)
space complexity: O(n)'''

#more optimised solution using hashing
'''nums = list(map(int,input("enter a num: ").split()))
tem = set()
for i in nums:
    if i in tem:
        print("true")
        break
    tem.add(i)
else:
    print("false")
    
time complexity: O(n)
space complexity: O(n)'''



#* leetcode :202 happy number
'''n = int(input("enter a nums: "))
storage = set()
while n!=1 and n not in storage:
    storage.add(n)
    sum = 0
    for i in str(n):
        sum += int(i)**2
    n = sum
print(n == 1)'''
     
#!--------------------------pointers concept----------------------------------   
#* leetcode : 167 two sum
'''num = list(map(int,input("enter a number: ").split()))
target = int(input("enter a target:"))
i = 0
j = len(num)-1
while True:
    temp = num[i]+ num[j]
    if temp == target: 
        print(i+1,j+1)
        break
    if temp < target:
        i+=1
    else:
        j-=1'''
    
    
        
    
#* LEETCODE 11. Container With Most Water

'''n = list(map(int,input("enter a number: ").split()))
storage = 0
i = 0
j = len(n)-1
for i in range(len(n)):
    area = min(n[i],n[j])*(j-i)
    storage = max(storage,area)
    if n[i]<n[j]:
        i+=1
    else:
        j-=1
print(storage)
'''  

#?method 2: using while loop
'''
n = list(map(int,input("enter a number: ").split()))
storage = 0
        i = 0
        j = len(n)-1
        #for i in range(len(n)):
        while i<j:
            area = min(n[i],n[j])*(j-i)
            storage = max(storage,area)
            if n[i]<n[j]:
                i+=1
            else:
                j-=1
        return storage
'''
#?palindrome number
'''ip = input("enter a user input: ")
new_ip=""
for i in ip:
    if i != " ":
        new_ip=new_ip+i
        check=new_ip[::-1]
if new_ip == check:
    print("Palindrome")
else:
    print("Not palindrome")
 #?method 2
ip = input("enter a user input: ")
ip = ip.replace(" ","")
check=ip[::-1]
if ip==check:
    print("Palindrome")
else:
    print("Not palindrome")'''



#! concept sliding window : mainly used for substring or subarray sequnces
#* 1423. Maximum Points You Can Obtain from Cards
'''class Solution:
    def maxScore(self, cp: List[int], k: int) -> int:
        i = 0
        j = len(cp)-k
        total = sum(cp[j:])
        res = total
        while j<len(cp):
            total -= cp[j]
            total += cp[i]
            res = max(res,total)
            i+=1
        return res'''

'''class Solution:
    def maxScore(self, cp: List[int], k: int) -> int:
        i = 0
        e = len(cp)-k
        total = sum(cp[e:])
        res = total

        for j in range(e, len(cp)):
            total -= cp[j]
            total += cp[i]
            res = max(res,total)
            i += 1

        return res'''



#? leetcode 3: length of longest substring without repeating characters
#! note: this code is not use sliding window so this code has error in some test cases
'''n = input()
result = ""
for i in n:
    if i in result:
        break
    if i not in result:
        result = result + i
        
print(len(result))'''

#! note: this code is use the sliding window concept so this code is correct for all test cases
'''class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        i = 0
        j = 0
        hash_set = set()
        res = 0
        for j in range(len(s)):
            while s[j] in hash_set:
                hash_set.remove(s[i])
                i+=1
            hash_set.add(s[j])
            res = max(res, len(hash_set))
        return res'''






# ! __________________________________________________________DAY 3 [29/07/2026]__________________________________________________________

#* greedy concept:

#? leetcode: 455 Assign Cookies
'''
child = list(map(int,input("enter a child: ").split()))
cookie = list(map(int,input("enter a cookie: ").split()))
#child.sort(child[::-1])
#cookie.sort(cookie[::-1])
child.sort(reverse = True)
cookie.sort(reverse = True)
i = 0
j = 0
count = 0
for i in range(len(child)):
    if j>=len(cookie):
        break
    if child[i]>cookie[j]:
        i+=1
    elif child[i]<=cookie[j]:
        count+=1
        j+=1
print(count)
'''

#! leetcode: 860. Lemonade Change

'''bills = list(map(int, input("enter a number:").split()))
five = 0
ten  = 0
for bill in bills:
    if bill == 5:
        five += 1
    elif bill == 10:
        if five == 0:
            print("false")
            break
        five -= 1
        ten += 1
    else:  # bill == 20
        if ten > 0 and five > 0:
            ten -= 1
            five -= 1
        elif five >= 3:
            five -= 3
        else:
            print("false")
            break
else:
    print("true")'''
    
    
'''class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        bills = list(map(int, input("enter a number:").split()))
        five = 0
        ten  = 0
        for bill in bills:
            if bill == 5:
                five += 1
            elif bill == 10:
                if five == 0:
                    return False
                    break
                five -= 1
                ten += 1
            else:  # bill == 20
                if ten > 0 and five > 0:
                    ten -= 1
                    five -= 1
                elif five >= 3:
                    five -= 3
                else:
                    return False
                    break
        else:
            return True'''
                


    
#*leetcode 55. Jump Game
"""Input: nums = [2,3,1,1,4]
Output: true
Explanation: Jump 1 step from index 0 to 1, then 3 steps to the last index.
"""
'''num = list(map(int,input("enter a number: ").split()))
d = len(num)-1
for i in range(d-1,-1,-1):
    if num[i]+i>=d:
        d=i
print(d==0)'''


# ! Recursion and #! backtracking concept

'''def venkata(n):
    if n==0:
        return
    else:
        return n*venkata(n-1)'''

#! backtracking concept
#* leetcode 46: permutations
'''num = list(map(int,input("enter a number: ").split()))
path = [ ]
res = [ ]
def back_track(num,path):
    if num == []:
        res.append(path)
        return
    for i in range(len(num)):
        back_track(num[:i]+num[i+1:], path+[num[i]])
back_track(num,[])
print(res)'''

#!combination 
#*leetcode 17 : letter combinations of a phone number

#class Solution:
 #   def letterCombinations(self, digits: str) -> List[str]:
'''digits = input("enter a number: ")
hash_map = {
    '2': "abc",
    '3': "def",
    '4': "ghi",
    '5': "jkl",
    '6': "mno",
    '7': "pqrs",
    '8': "tuv",
    '9': "wxyz"
}
result = []
def backtrack(i,path):
    if i == len(digits):
        result.append(path)
        return
    for v in hash_map[ digits[i] ]:
        backtrack(i+1,path+v)
backtrack(0,"")
print(result) #return result'''

# ! __________________________________________________________DAY 4 [30/07/2026]__________________________________________________________
#? leetcode : 51. N-Queens
#*concept: backtracking
'''class Solution:
    def solveNQueens(self,n):
        
        res = []
        board = [["." * n for _ in range(n)] for _ in range(n)] 
        board = [["." for _ in range(n)] for _ in range(n)]

        def is_safe(row, col):
            # Check upper column
            for i in range(row):
                if board[i][col] == "Q":
                    return False
            
            # Check left-upper diagonal
            i, j = row - 1, col - 1
            while i >= 0 and j >= 0:
                if board[i][j] == "Q":
                    return False
                i -= 1
                j -= 1
                
            # Check right-upper diagonal
            i, j = row - 1, col + 1
            while i >= 0 and j < n:
                if board[i][j] == "Q":
                    return False
                i -= 1
                j += 1
                
            return True

        def backtrack(row):
            if row == n:
                res.append(["".join(r) for r in board])
                return
            
            for col in range(n):
                if is_safe(row, col):
                    board[row][col] = "Q"
                    backtrack(row + 1)
                    board[row][col] = "."

        backtrack(0)
        return res
    
n = int(input("Enter value of n: "))

obj = Solution()
ans = obj.solveNQueens(n)
print(ans)'''


#! 79. Word Search
'''def exist(self, board, word):
    row , col = len(board),len(board[0])
    visited = set()
    def backtrack(r,c,i):
        if i == len(word):
            return True
        if r<0 or c<0 or r==row or c==col or (r,c) in visited or board[r][c]!=word[i]:
            return False
        visited.add((r,c))
        res=(backtrack(r-1,c,i+1) or
        backtrack(r,c-1,i+1) or
        backtrack(r+1,c,i+1) or
        backtrack(r,c+1,i+1))
        visited.remove((r,c))
        return res

    for r in range(row):
        for c in range(col):
            if backtrack(r,c,0):
                return True
    return False'''
    
    
#! Rat in a Maze in gfg
'''class Solution:
    def ratInMaze(self, maze):
        n = len(maze)
        visited = set()
        res = []
        def backtrack(r,c,path):
            if r==n-1 and c==n-1:
                res.append(path)
                return
            if r<0 or c<0 or r==n or c==n or (r,c) in visited or maze[r][c]==0:
                return
            visited.add((r,c))
            backtrack(r-1,c,path+"U")
            backtrack(r+1,c,path+"D")
            backtrack(r,c-1,path+"L")
            backtrack(r,c+1,path+"R")
            visited.remove((r,c))
        backtrack(0,0,"")
        return sorted(res)
    
maze = list(map(int,input("enter a maze: ").split()))
obj = Solution()
ans = obj.ratInMaze(maze)
print(ans)'''
        
 #?taking input from user and print the output       
'''class Solution:
    def printNumber(self,num):
        return num
num = int(input())
obj = Solution
print(obj().printNumber(num))'''
    
    
    
#!DIJIKSTRA'S ALGORITHM gfg
# Dijkstra Algorithm
class Solution:
    def dijkstra(self, no_v, edges, src):
        distance = [float("inf")] * no_v
        distance[src] = 0
        adj = [[] for _ in range(no_v)]
        for u, v, w in edges:
            adj[u].append((v, w))
            adj[v].append((u, w)) 
        pq = []
        heapq.heappush(pq, (0, src))
        while pq:
            d, u = heapq.heappop(pq)
            if d > distance[u]:
                continue
            
            for v, w in adj[u]:
                if distance[u] + w < distance[v]:
                    distance[v] = distance[u] + w
                    heapq.heappush(pq, (d+w, v))
        return distance



#!heap concept (basics)
'''import heapq
nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
heapq.heapify(nums)  # Convert the list into a min-heap
print("Min-Heap:", nums)
heapq.heappush(nums, 7)  # Add an element to the heap
print("After pushing 7:", nums)
min_element = heapq.heappop(nums)  # Remove and return the smallest element
print("Popped min element:", min_element)
print("After popping:", nums) '''
#* input: 3 1 4 1 5 9 2 6 5
'''#* output: 
Enter numbers separated by spaces: Min-Heap: [1, 1, 2, 3, 5, 9, 4, 6, 5]
After pushing 7: [1, 1, 2, 3, 5, 9, 4, 6, 5, 7]
Popped min element: 1
After popping: [1, 3, 2, 5, 5, 9, 4, 6, 7] '''
#!because ouput
'''
        1
      /   \
     3     2
    / \   / \
   5   5 9   4
  /
 6
'''




    
    
    
    