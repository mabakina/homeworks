# задача 1: скрабл
s=list(input())
summ=0
d={'AEIOULNSTRАВЕИНОРСТ':1, 'DGДКЛМПУ':2, 'BCMPБГЁЬЯ':3, 'FHVWYЙЫ':4, 'KЖЗХЦЧ':5, 'ZXШЭЮ':8, 'QZФЩЪ':10}
for i in s:
    for k in d:
        for j in k:
            if j == i:
                summ+=d[k]
print(summ)
