# разминка 4
a=list()
b=int(input())
c=0
while b!=0:
    a.append(b)
    b=int(input())
    if b<0:
        c=1
if c==1:
    for i in range(len(a)):
        a[i]=-a[i]
print(a)
