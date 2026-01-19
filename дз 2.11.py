#11 фибоначчи
n=int(input())
a=1
b=0
c=0
for i in range(3, n+1):
    c=a+b
    a=b
    b=c
print(c)
