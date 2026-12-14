'''frog jump with k distance'''
def frog_jump(ht,n,k,dp):
    if n==0:
        return 0
    if dp[n]!=-1:
        return dp[n]
    min_energy=float('inf')
    for jump in range(1,k+1):
        if n-jump>=0:
            energy=frog_jump(ht,n-jump,k,dp)+abs(ht[n]-ht[n-jump])
            min_energy=min(energy,min_energy)
    dp[n]=min_energy
    return dp[n]
ht=[10,20,30,10]
n=len(ht)-1
k=3
dp=[-1]*len(ht)
print(frog_jump(ht,n,k,dp))