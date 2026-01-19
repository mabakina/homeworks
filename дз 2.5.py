#5 калькулятор
m=input()
for i in range(len(m)):
    if m[i]=='+' or m[i]=='-' or m[i]=='/' or m[i]=='*':
        a=float(m[:i])
        b=float(m[i+1:])
        c=m[i]
if c=='+':
    print(a+b)
elif c=='-':
    print(a-b)
elif c=='*':
    print(a*b)
else:
    print(a/b)
