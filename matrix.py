# arr = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# row=len(arr)
# col=len(arr[0])
# for i in range(row):
#     for j in range(col):
#         print(arr[i][j],end=" ")
#     print()
'''matrix in col wise'''
# arr = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# row=len(arr)
# col=len(arr[0])
# for j in range(col):
#     for i in range(row):
#         print(arr[i][j],end=" ")
#     print()

# arr = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# r=len(arr)
# c=len(arr[0])
# total=0
# for i in range(r):
#     for j in range(c):
#         total+=arr[i][j]
# print(total)
'''transpose matrix'''
# arr = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# row=len(arr)
# col=len(arr[0])
# res=[[0]*row for i in range(col) ]
# for i in range(row):
#     for j in range(col):
#         res[j][i]=arr[i][j]
# print(res,end=" ")
# arr = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# n=len(arr)
# for i in range(n):
#     for j in range(i+1,n):
#         arr[i][j],arr[j][i]=arr[j][i],arr[i][j]
# for row in arr:
#     print(row)
'''rotate 90 degress clockwise'''
# arr = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# n=len(arr)
# for i in range(n):
#     for j in range(i+1,n):
#         arr[i][j],arr[j][i]=arr[j][i],arr[i][j]
# for i in range(n):
#     arr[i].reverse()
# for row in arr:
#     print(row)
'''rotate matrix 90 degrees in anti clock wise'''
# arr = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# n=len(arr)
# for i in range(n):
#     for j in range(i+1,n):
#         arr[i][j],arr[j][i]=arr[j][i],arr[i][j]
# arr.reverse()
# for row in arr:
#     print(row) 
'''set matrix to zero'''
# arr = [
#     [1, 2, 3],
#     [4, 0, 6],
#     [7, 8, 9]
# ]
# rows = len(arr)
# cols = len(arr[0])
# zero_rows = []
# zero_cols = []
# for i in range(rows):
#     for j in range(cols):
#         if arr[i][j] == 0:
#             zero_rows.append(i)
#             zero_cols.append(j)
# for i in zero_rows:
#     for j in range(cols):
#         arr[i][j] = 0
# for j in zero_cols:
#     for i in range(rows):
#         arr[i][j] = 0
# for row in arr:
#     print(row)