def frog_jump(ht,n,dp):
    if n==0:
        return 0
    if dp[n]!=-1:
        return dp[n]
    one_jump=frog_jump(ht,n-1,dp)+abs(ht[n]-ht[n-1])
    two_jump=float('inf')
    if n>1:
        two_jump=frog_jump(ht,n-2,dp)+abs(ht[n]-ht[n-2])
    dp[n]=min(one_jump,two_jump)
    return dp[n]
ht=[10,20,30,10]
n=len(ht)-1
dp=[-1]*len(ht)
print(frog_jump(ht,n,dp))