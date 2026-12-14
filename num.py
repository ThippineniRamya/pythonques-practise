'''binary to deciaml'''
# num=11101
# decimal=0
# power=0
# while num!=0:
#     digi=num%10
#     decimal=decimal+digi*(power**2)
#     num//=10
#     power+=1
# print(decimal)
'''gcd'''
# a=12
# b=18
# while b!=0:
#     a,b=b,a%b
# print("gcd :",a)
'''lcm'''
# a=12
# b=18
# x,y=a,b
# while b!=0:
#     a,b=b,a%b
# gcd=a
# lcm=(x*y)//gcd
# print("lcm : ",lcm)
'''deciaml to binary'''
# num = 10
# binary = ""

# while num > 0:
#     rem = num % 2
#     binary = str(rem) + binary
#     num = num // 2
# print(binary)
'''remove duplicates'''
# num=[1,2,2,3,3,4,5,6,7]
# freq={}
# for i in num:
#     if i not in freq:
#         freq[i]=1
#     else:
#         freq[i]+=1
# for key in freq:
#     if freq[key]==1:
#         print(key,end="")

'''right rotation k'''
# nums=[1,2,3,4,5]
# k=2
# n=len(nums)
# k=k%n
# for i in range(k):
#     last=nums[-1]
#     for j in range(n-1,0,-1):
#         nums[j]=nums[j-1]
#     nums[0]=last
# print(nums)
'''pascels triangel'''
# n = 5
# for i in range(n):
#     num = 1
#     for j in range(n-i-1):
#         print(" ",end="")
#     for j in range(i + 1):
#         print(num, end=" ")
#         num = num * (i - j) // (j + 1) 
#     print()

'''left rotation k'''
# nums=[1,2,3,4,5]
# k=2
# n=len(nums)
# k=k%n
# for i in range(k):
#     first=nums[0]
#     for  j in range(n-1):
#         nums[j]=nums[j+1]
#     nums[-1]=first
# print(nums)
'''generate all substrings '''
# s = "cat"
# n = len(s)
# i = 0
# while i < n:
#     j = i
#     t = ""
#     while j < n:
#         t += s[j]
#         print(t)
#         j += 1
#     i += 1
'''longest substring without duplicates'''
# s = "abcabcbb"
# n = len(s)
# i = 0
# max_len = 0
# longest = ""
# while i < n:
#     j = i
#     t = ""
#     while j < n:
#         if s[j] in t:
#             break
#         t += s[j]
#         if len(t) > max_len:
#             max_len = len(t)
#             longest = t
#         j += 1
#     i += 1
# print("Longest substring:", longest)
# print("Length:", max_len)
'''longst palindromic substrings'''
# s = "babad"
# n = len(s)
# i = 0
# longest = ""
# max_len = 0
# while i < n:
#     j = i
#     t = ""
#     while j < n:
#         t += s[j]
#         if t == t[::-1]:
#             if len(t) > max_len:
#                 max_len = len(t)
#                 longest = t
#         j += 1
#     i += 1
# print("Longest palindrome:", longest)
# print("Length:", max_len)
''''''
