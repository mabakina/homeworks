# №2: сортировка пузырьком
m=[3,2,5,1,6,7,9,3,5,1,7,3,4,1]
def decorator_function(func):
    def comments():
        print('Ладно, отсортируем твой список')
        print('сортируем с помощью функции {}'.format(func))
        func()
        print("принимай работу")
    return comments
@decorator_function
def sorting(n: list) -> list:
    assert isinstance(n, list), "не получится, это не список"
    assert len(n) > 0, "не получится, это пустой список"
    for i in range(len(n)):
        for j in range(len(n)-i-1):
            if n[j] > n[j+1]:
                n[j], n[j+1] = n[j+1], n[j]
    return n
print(sorting(m))
