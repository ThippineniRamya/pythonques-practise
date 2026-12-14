'''bubble sorting '''
# arr = [64, 34, 25, 12, 22, 11, 90]
# n=len(arr)
# for i in range(n):
#     for j in range(0,n-i-1):
#         if arr[j]>arr[j+1]:
#             arr[j],arr[j+1]=arr[j+1],arr[j]
# print("sorted arrays is :",arr)
'''selection sorting'''
# arr = [5, 3, 8, 1, 2]
# n=len(arr)
# for i in range(n):
#     index=i
#     for j in range(i+1,n):
#         if arr[j]<arr[index]:
#             index=j
#     arr[i],arr[index]=arr[index],arr[i]
# print(arr)
'''insertion sorting '''
# arr = [5, 3, 8, 1, 2]
# for i in range(1, len(arr)):
#     key = arr[i]
#     j = i - 1
#     while j >= 0 and arr[j] > key:
#         arr[j + 1] = arr[j]
#         j -= 1
#     arr[j + 1] = key
# print(arr)
'''merge sorting'''

'''quick sort'''
# def quick(arr):
#     if len(arr)<=1:
#         return arr
#     pivot=arr[0]
#     right=[]
#     left=[]
#     for i in arr[1:]:
#         if i<=pivot:
#             left.append(i)
#         else:
#             right.append(i)
#     return quick(left)+[pivot]+quick(right)
# arr=[5, 3, 8, 1, 2]
# print(quick(arr))

