#6 песочные часы
print('*******')
for i in range(1, 6):
    if i<3:
        print(' '*i+'*'+' '*(5-2*i)+'* \n')
    elif i==3:
        print(' '*i+'* \n')
    else:
        print(' '*(6-i)+'*'+' '*(2*i-7)+'* \n')
print('*******')
