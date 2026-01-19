# разминка 6
w=['qwerty', 'hhhhhhhhhhttp', 'three mice', 'http://but only one peace of cheese', 'and this cheese', 'http://is for cat', 'how sad']
u=w.copy()
for i in w:
    if not i.startswith('http://'):
        u.remove(i)
print(u)
