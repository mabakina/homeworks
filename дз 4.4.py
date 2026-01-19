#4: угадай число
def ugadayka():
    print('Хочешь числа поугадывать? да/нет')
    desision = input()
    if desision=='да' or 'Да':
         import random
    a=random.randint(1, 100)
    print('угадай число')
    for i in range(10):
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
ugadayka()
