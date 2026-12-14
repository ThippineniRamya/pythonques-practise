'''usin grecurssion min cost of climblinf=g stairs'''
# def min_cost(cost,n):
#     if n==0:
#         return cost[0]
#     if n==1:
#         return cost[1]
#     return cost[n]+min(min_cost(cost,n-1),min_cost(cost,n-2))
# cost = [10, 15, 30]
# n = 2
# print(min_cost(cost, n))
'''using memeozation in dp'''
# def min_cost(cost,n,dp):
#     if n==0:
#         return cost[0]
#     if n==1:
#         return cost[1]
#     if dp[n]!=-1:
#         return dp[n]
#     dp[n]=cost[n]+min(min_cost(cost,n-1,dp),min_cost(cost,n-2,dp))
#     return dp[n]
# cost = [10, 15, 20]
# n = len(cost)
# dp = [-1] * n
# print(min(
#     min_cost(cost, n - 1, dp),
#     min_cost(cost, n - 2, dp)
# ))

'''using tabulation'''
# def min_cost(cost):
#     n=len(cost)
#     dp=[0]*n
#     dp[0]=cost[0]
#     dp[1]=cost[1]
#     for i in range(2, n):
#         dp[i] = cost[i] + min(dp[i - 1], dp[i - 2])
#     return min(dp[n - 1], dp[n - 2])
# cost = [10, 15, 20]

# print(min_cost(cost))