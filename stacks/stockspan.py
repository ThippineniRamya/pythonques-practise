stock=[100,80,60,70,60,75,85]
stack=[]
n=len(stock)
ans=[0]*n
for i in range(n):
    while len(stack)!=0 and stock[stack[-1]]<stock[i]:
        stack.pop()
    if len(stack)==0:
        ans[i]=i+1
    else:
        ans[i]=i-stack[-1]
    stack.append(i)
print(ans)