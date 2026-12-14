'''four right angled trinagles '''
# n=5
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ",end=" ")
#     for j in range(i+1):
#         print("*",end=" ")
#     print()

# n=5
# for i in range(n):
#     for j in range(i):
#         print(" ",end=" ")
#     for j in range(n-i):
#         print("*",end=" ")
#     print()

# n=5
# for i in range(n):
#     for j in range(n-i):
#         print("*",end=" ")
#     print()

# n=5
# for i in range(n):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()

'''pyramid'''
# n=5
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ",end="")
#     for j in range(i+1):
#         print("*",end=" ")
#     print()
'''inverted pyramid'''
# n=5
# for i in range(n):
#     for  j in range(i):
#         print(" ",end="")
#     for j in range(n-i):
#         print("*",end=" ")
#     print() 

'''hill pyramid'''
# n=5
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ",end=" ")
#     for j in range(2*i+1):
#         print("*",end=" ")
#     print()
'''inverted hill pryamid'''
# n=5
# for i in range(n):
#     for j in range(i):
#         print(" ",end=" ")
#     for j in range(2*(n-i)-1):
#         print("*",end=" ")
#     print()
'''diamond pattern'''
# n=4
# for i in range(n-1):
#     for j in range(n-i-1):
#         print(" ",end=" ")
#     for j in range(2*i+1):
#         print("*",end=" ")
#     print()
# for i in range(n):
#     for j in range(i):
#         print(" ",end=" ")
#     for j in range(2*(n-i)-1):
#         print("*",end=" ")
#     print()

'''triangles with number '''
# n=5
# p=5
# for i in range(n):
#     for j in range(i+1):
#         print(p,end=" ")
#     p-=1
#     print()

# n=5

# for i in range(n):
#     p=1
#     for j in range(i+1):
#         print(p,end=" ")
#         p+=1
#     print()

# n=5
# for i in range(n):
#     for j in range(i+1):
#         if i%2==0:
#             print("1",end=" ")
#         else:
#             print("0",end=" ")
#     print()

# n=5
# for i in range(n):
#     for j in range(i+1):
#         print(j+1,end=" ")
#     print()

# n=5
# for i in range(n):
#     for j in range(i,-1,-1):
#         print(j+1,end=" ")
#     print() 

# n=5
# for i in range(n):
#     for j in range(i+1):
#         print(i+1,end=" ")
#     print()

# n=5
# for i in range(n):
#     for j in range(i+1):
#         print(n-i,end=" ")
#     print()

# n=5
# for i in range(n):
#     for j in range(i+1):
#         print(n-j,end=" ")
#     print()

# n=5
# for i in range(n):
#     for j in range(i,-1,-1):
#         print(n-j,end=" ")
#     print()
'''hallow square'''
# n=5
# for i in range(n):
#     for j in range(n):
#         if i==0 or i==n-1 or j==0 or j==n-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
'''hallow triangle '''
# n=5
# for i in range(n):
#     for j in range(n):
#         if i==n-1 or j==0 or i==j:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# n=5
# for i in range(n):
#     for j in range(n-i):
#         if i==0 or j==0 or i+j==n-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# n=5
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ",end=" ")
#     for j in range(i+1):
#         if i== n-1 or j==0 or i==j:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# n=5
# for i in range(n):
#     for j in range(i):
#         print(" ",end=" ")
#     for j in range(n-i):
#         if i==0 or j ==0 or  j == n-i-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

'''butterfly'''
# n=5
# for i in range(1,n+1):
#     print("*"*i+' '*(2*n-2*i)+'*'*i)
# for i in range(n,0,-1):
#     print("*"*i+' '*(2*n-2*i)+'*'*i)
'''halloe diamond'''