# разминка 5
ll=[5,7,1,4,8,9,2,3]
s1=0
s2=0
for i in range(len(ll)):
    if i%2==0:
        s1+=ll[i]
    else:
        s2+=ll[i]
print(s1/s2)
