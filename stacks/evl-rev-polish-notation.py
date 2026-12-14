tokens=["2","1","+","3","*"]
stack=[]
for token in tokens:
    if token not in "+-*/":
        stack.append(int(token))
    else:
        a=stack.pop()
        b=stack.pop()
        if token=='+':
            stack.append(a+b)
        elif token=='*':
            stack.append(a*b)
        elif token =="-":
            stack.append(a-b)
        else:
            ch=int(a/b) if a*b >0 else -a(-a//b)
            stack.append(ch)
print(stack[0])
