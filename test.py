'''3 sum'''
# nums=[-1,0,1,2,-1,-4]
# res=[]
# n=len(nums)
# for i in range(n):
#     for j in range(i+1,n):
#         for k in range(j+1,n):
#             sum_three=nums[i]+nums[j]+nums[k]
#             if sum_three==0:
#                 trip=[nums[i],nums[j],nums[k]]
#                 trip.sort()
#                 if trip not in res:
#                     res.append(trip)
# print(res)
'''best time to buy and sell stockss'''
# prices = [7,1,5,3,6,4]
# min_price=prices[0]
# max_profit=0
# for i  in range(len(prices)):
#     min_price=min(min_price,prices[i])
#     max_profit=max(max_profit,prices[i]-min_price)
# print(max_profit)

# def con_dup(arr):
#     n=len(arr)
#     for i in range(n):
#         for j in range(i+1,n):
#             if arr[i]==arr[j]:
#                 return True
#         return False
# arr=[1,2,3,4]
# print(con_dup(arr))
'''product except itself'''
# l=[1,2,3,4]
# n=len(l)
# res=[]
# for i in range(n):
#     pro=1
#     for j in range(n):
#         if i!=j:
#             pro*=l[j]
#     res.append(pro)
# print(res)
'''maximum sub array sum'''
# def sub(nums):
#     max_sub=nums[0]
#     total=0
#     for i in range(len(nums)):
#         total=total+nums[i]
#         max_sub=max(max_sub,total)
#         if total<0:
#             total=0
#     return max_sub
# nums=[-2,1,-3,4,-1,2,1,-5,4]
# print(sub(nums))

'''container with most water'''
# ht=[1, 8, 6, 2, 5, 4, 8, 3, 7]
# n=len(ht)
# max_area=0
# left=0
# right=n-1
# while left<right:
#     dis=right-left
#     min_ht=min(ht[left],ht[right])
#     area=dis*min_ht
#     if area>max_area:
#         max_area=area
#     if ht[left]<ht[right]:
#         left+=1 
#     else:
#         right-=1
# print(max_area)

'''move all zero at end'''
# nums=[0, 1, 0, 3, 12]
# pointer=0
# for i in range(len(nums)):
#     if nums[i]!=0:
#         nums[i],nums[pointer]=nums[pointer],nums[i]
#         pointer+=1
# print(nums)
'''reverse  astring '''
# string="hello"
# word=list(string)
# l=0
# r=len(word)-1
# while l<r:
#     word[l],word[r]=word[r],word[l]
#     l+=1
#     r-=1
# print("".join(word))
'''chcek palindrome number'''
# s="madam"
# l=0
# r=len(s)-1
# ispalin=True
# while l<r:
#     if s[l]!=s[r]:
#         ispalin=False
#         break
#     l+=1
#     r-=1
# print(ispalin)
'''first non repeating charecter'''
# s="swiss"
# fre={}
# for i in s:
#     if i not in fre:
#         fre[i]=1
#     else:
#         fre[i]+=1
# for key  in fre:
#     if fre[key]==1:
#         print(key)
#         break
'''remove all duplicate charecters from a string '''
# string="programming"
# dup=""
# for i in string:
#     if i not in dup:
#         dup+=i
# print(dup)
'''longest word in a string'''
# s="I love programming"
# word=s.split()
# longest=""
# for i in word:
#     if i >longest:
#         longest=i
# print(longest)
'''string compression '''
# s="aabbccc"
# freq={}
# for i in s:
#     if i not in freq:
#         freq[i]=1
#     else:
#         freq[i]+=1
# res=[]
# for key,val in freq.items():
#     res.append(key+str(val))
# print(res)
# print("".join(res))


# people=[3,2,2,1]
# limit=3
# n=len(people)
# boat=0
# left=0
# right=n-1
# while left<right:
#     if people[left]+people[right]<=limit:
#         left+=1
#     right-=1
#     boat+=1
# print(boat)

# class Min_stack:
#     def __init__(self):
#         self.stack=[]
#     def push(self,val):
#         if len(self.stack)==0:
#             self.append([val,val])
#         else:
#             mini=self.stack[-1][1]
#             new_min=min(mini,val)
#             self.stack.append([val,new_min])
#     def pop(self):
#         if len(self.stack)!=0:
#             self.stack.pop()
#     def top(self):
#         if len(self.stack)==0:
#             return None
#         return self.stack[-1][0]
#     def get_min(self):
#         if len(self.stack)==0:
#             return None
#         return self.stack[-1][1]


# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
# n1 = Node(10)
# n2 = Node(20)
# n3 = Node(30)
# n1.next = n2
# n2.next = n3
# head = n1
# temp = head
# while temp is not None:
#     print(temp.data, end=" → ")
#     temp = temp.next
# print("None")



# nums=[1,2,3,4,5,6]
# n=len(nums)
# target=4
# res=[]
# for i in range(n):
#     for j in range(i+1,n):
#         if nums[i]+nums[j]==target:
#             print([i,j])


# def long(s):
#     n=len(s)
#     longest=""
#     def exapnd(left,right):
#         while left>=0 and right<n and s[left]==s[right]:
#             left-=1
#             right+=1
#         return s[left+1:right]
#     for i in range(n):
#         odd_palin=exapnd(i,i)
#         even_palin=exapnd(i,i+1)
#         if len(odd_palin)>len(longest):
#             longest=odd_palin
#         if len(even_palin)>len(longest):
#             longest=even_palin
#     return longest
# print(long("babad"))

# nums=[1,2,3,4]
# n=len(nums)
# res=[]
# for i in range(n):
#     pro=1
#     for j in range(n):
#         if i!=j:
#             pro*=nums[j]
#     res.append(pro)
# print(res)



# str_=["eat", "tea", "tan", "ate", "nat", "bat"]
# group={}
# for word in str_:
#     sorted_word="".join(sorted(word))
#     if sorted_word not in group:
#         group[sorted_word]=[]
#     group[sorted_word].append(word)
# print(group) 
# print(list(group.values()))
# print(sorted_word)

'''is subsequecnce'''
# s="abcde"
# t="ace"
# i=0
# j=0
# n=len(s)
# m=len(t)
# while i<n and j<m:
#     if s[i]==t[j]:
#         i+=1
#     j+=1
# print(j==m)

# s="python is easy to learn"
# res=[]
# for word in s.split():
#     rev=""
#     for ch in word:
#         rev=ch+rev
#     res.append(rev)
#     print(" ".join(rev))

# s = "hello world python"

# words = s.split()
# result = []

# for word in words:
#     rev = ""
#     for ch in word:
#         rev = ch + rev
#     result.append(rev)

# print(" ".join(result))

# n=7
# fact=0
# for i in range(1,n+1):
#     if n%i==0:
#         fact+=1
# if fact==2:
#     print("prime")
# else:
#     print("not prime")

# matrix=[
#     [1,2,3,4],
#     [5,6,7,7]
# ]
# row=len(matrix)
# col=len(matrix[0])
# res=[[0]*row for _ in range(col)]
# for i in range(row):
#     for j in range(col):
#         res[j][i]=matrix[i][j]
# print(res) 

# matrix=[
#     [1,2,3,4],
#      [5,6,7,8],
#      [9,10,1,1],
#      [12,13,11,15]
#  ]

# n=len(matrix)
# for i in range(n-1):
#     for j in range(i+1,n):
#         matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
# for i in range(n):
#     matrix[i].reverse()
# for row in matrix:
#     print(row)
# n1=[1,2]
# n2=[3,4]
# arr=n1+n2
# s=arr.sort()
# n=len(arr)
# mid=n//2
# if n%2==1:
#     med=arr[mid]
# else:
#     med=(arr[mid]+arr[mid-1])/2
# print(med)


# tokens = ["2", "1", "+", "3", "*"]
# stack=[]
# for token in tokens:
#     if token not in "+*-/":
#         stack.append(int(token))
#     else:
#         a=stack.pop()
#         b=stack.pop()
#         if token=="+":
#             stack.append(a+b)
#         elif token=="-":
#             stack.append(a-b)
#         elif token=="*":
#             stack.append(a*b)
#         else:
#             cal=int(a/b) if a*b>0 else -(-a//b)
#             stack.append(cal)
# print(stack[0])

# def min_cost(cost):
#     n=len(cost)
#     dp=[0]*n
#     dp[0]=cost[0]
#     dp[1]=cost[1]
#     for i in range(2,n):
#         dp[i]=cost[i]+min(dp[i-1],dp[i-2])
#     return min(dp[n-1],dp[n-2])
# cost=[10,15,20]
# print(min_cost(cost))

# def frog(ht,n,dp):
#     if n==0:
#         return 0
#     if dp[n]!=0:
#         return dp[n]
#     one=frog(ht,n-1,dp)+abs(ht[n]-ht[n-1])
#     two=float('inf')
#     if n>1:
#         two=frog(ht,n-2,dp)+abs(ht[n]-ht[n-2])
#     dp[n]=min(one,two)
#     return dp[n]

# coins = [1,2,5]
# amount=11
# n=len(coins)
# res=[]
# for i in range(n-1,-1,-1):
#     while amount>=coins[i]:
#         res.append(coins[i])
#         amount-=coins[i]
# print(len(res))
# print(res)


# words = ["Ramya123", "hello", "ABC", "Python45", "test123"]
# count=0
# for word in words:
#     digit=0
#     cap=0
#     for ch in word:
#         if ch.isdigit():
#             digit+=1
#         if ch.isupper():
#             cap+=1
#     if digit>0 and cap>0:
#         count+=1
# print(count)

# coins = [1,2,5]
# amount=11
# n=len(coins)
# res=[]
# for i in range(n-1,-1,-1):
#     while amount>=coins[i]:
#         res.append(coins[i])
#         amount-=coins[i]
# print(res)
# print(len(res))

# n=4
# p=1
# for i in range(n):
#     for j in range(i+1):
#         print(p,end=" ")
#         p+=1
#     print()

# arr = [1, 2, 3, -1, 4, 5, 6, 7, -2, 8]
# current = []
# max_subarray = []
# for num in arr:
#     if num > 0:
#         current.append(num)
#         if len(current) > len(max_subarray):
#             max_subarray = max(max_subarray,current)
#     else:
#         current = []
# print("Maximum length:", len(max_subarray))
# print("Subarray:", max_subarray)


n=int(input("enter your number"))
fact=0
for i in range(1,n+1):
    if n%i==0:
        fact+=1
if fact==2:
    print("prime")
else:
    print("not prime")