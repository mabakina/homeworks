# задача 3: пузырёк
import random
n=int(input())
import time
a=[]
for i in range(1, n+1):
    a.append(random.randint(-1000, 1000))
start=time.time()
for i in range(n):
    for j in range(n-i-1):
        if a[j] > a[j+1]:
            a[j], a[j+1] = a[j+1], a[j]
end=time.time()
print(end-start)
# при n=10 время 0.0009999275207519531
# при n=100 0.003000020980834961 
# при n=1000 0.12899994850158691
# при n=10000 - 17 с.
# при n=100000 - около получаса. 
# вывод: такую сортировку разумно применять только для небольших (n<1000) массивов
