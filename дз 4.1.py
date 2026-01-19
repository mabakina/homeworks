# №1: минимум в списке
exlist = [-11, -333, 40, 86, 70, -333]
def minimum(li: list) -> list:
    assert isinstance(li, list), "не получится, это не список"
    assert len(li) > 0, "не получится, это пустой список"
    a=100000000000
    for i in li:
        if i<a:
            a=i
    n=[]
    for j in range(len(li)):
        if li[j]==a:
            n.append(j)
    return n
print(minimum(exlist))
