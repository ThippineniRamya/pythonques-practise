# for i in range(6,1,-1):
'''print 1 to 5 using recurssion'''
# def num(n):
#     if n==0:
#         return 
#     num(n-1)
#     print(n)
# num(5)

'''print 5 to 1 using recurssion'''
# def num(n):
#     if n==0:
#         return 
#     print(n)
#     num(n-1)
   
# num(5)

"""get none valeu"""
# def num(n):
#     if n==0:
#         return 
#     print(n)
#     num(n-1)
   
# print(num(5))

'''Find the sum of numbers from 1 to N.using recurssion'''
# def sum_num(n):
#     if n==1:
#         return 1
#     return n+sum_num(n-1)
# print(sum_num(5))
'''factorial of function'''
# def factorial(n):
#     if n==1:
#         return 1
#     return n*factorial(n-1)
# print(factorial(5))
'''power of a number using recursion'''
# def pow(base,exp):
#     if exp==0:
#         return 1
#     return base*pow(base,exp-1)
# print(pow(2,5))
'''coutn of digits'''
# def count_digit(digit,count):
#     if digit==0:
#         return count
#     return count_digit(digit//10,count+1)
# print(count_digit(51235,0))

# l=[10,20,30,40]
# sum=0
# for i in l:
#     sum+=i
# print(sum)

# '''even number suisng recursisio'''''

'''fibnocci using recursion'''
# def fib(n):
#     if n<=1:
#         return n
#     return fib(n-1)+fib(n-2)
# n=int(input("enter number"))
# res=[]
# for i in range(n):
#     res.append(fib(i))
#     # print(fib(i),end=" ")
# print(res)
'''print n to 1'''
# def num(n):
#     if n==0:
#         return 0
#     print(n)
#     num(n-1)
# num(5)
'''print 1 to n'''
# def num(n):
#     if n==0:
#         return 0
#     num(n-1)
#     print(n)
# num(5)
'''sum of numbers'''
# def sum_num(n):
#     if n==0:
#         return 0
#     return n+sum_num(n-1)
# print(sum_num(5))
'''factorial using recurssion'''
# def fact(n):
#     if n==0:
#         return 1
#     return n*fact(n-1)
# print(fact(4))
'''Power of a Number'''
# def pow(base,exp):
#     if exp==0:
#         return 1
#     return base*pow(base,(exp-1))
# print(pow(2,4))
'''count of digit'''
# def cout_digit(digi,count):
#     if digi==0:
#         return count
#     return cout_digit(digi//10,count+1)
# print(cout_digit(12345,0))
'''fibnocci '''
# def fib(n):
#     if n<=1:
#         return 1
#     return fib(n-1)+fib(n-2)
# print(fib(10))
'''sum of elemnt sin alist'''
# def sum_list(nums):
#     if len(nums) == 0:
#         return 0
#     return nums[0] + sum_list(nums[1:])
# nums = [10, 20, 30, 40, 50]
# print(sum_list(nums))