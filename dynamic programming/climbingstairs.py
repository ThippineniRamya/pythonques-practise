'''using math'''
def climb(n):
    if n==1:
        return 1
    a,b=1,2
    for i in range(3,n+1):
        a,b=b,a+b
    return b
print(climb(5))
'''using memozation in dp'''
def climb(n):
    if n==1:
        return 1
    dp=[0]*(n+1)
    dp[1]=1
    dp[2]=2
    for i in range(3,n+1):
        dp[i]=dp[i-1]+dp[i-2]
    return dp[n]
print(climb(5))

