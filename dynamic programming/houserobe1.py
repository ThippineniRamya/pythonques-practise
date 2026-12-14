def house(nums):
    n=len(nums)
    if n==1:
        return nums[0]
    
    dp=[0]*n
    dp[0]=nums[0]
    dp[1]=max(nums[0],nums[1])
    for i in range(2,n):
        robe_current=nums[i]+dp[i-2]
        skip=dp[i-1]
        dp[i]=max(robe_current,skip)
    return dp[n-1]
def rob(nums):
    n=len(nums)
    if n==1:
        return nums[0]
    case1=house(nums[:-1])
    case2=house(nums[1:])
    return max(case1,case2)
print(rob([2,3,2]))
