#9 предпоследнее число
b=int(input())
a=list()
while b!=0:
    a.append(b)
    b=int(input())
c=-1000000000000
for i in a:
    if i>c:
        c=i
d=-1000000000000
for i in a:
    if i>d and i<c:
        d=i
print(d)
