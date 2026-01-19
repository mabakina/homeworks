#4 угадай число
import random
a=random.randint(1, 100)
print('угадай число')
for i in range(1, 11):
    b=int(input())
    if b==a:
        print('угадал')
        break
    elif a>b:
        print('нет, моё число больше')
    else:
        print('нет, моё число меньше')
if b!=a:
    print('ну всё, ты проиграл')
