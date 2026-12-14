path = "/a/b/a/.."
stack=[]
for i in path.split("/"):
    if i=="" or i==".":
        continue
    elif i=="..":
        if len(stack)!=0:
            stack.pop()
    else:
        stack.append(i)
res="/"+"/".join(stack)
print(res)