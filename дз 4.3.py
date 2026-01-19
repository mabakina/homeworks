# №3: нуклеотидная последовательность
g=int(input())
def nucleotides(np: int) -> str:
    assert isinstance(np, int), "ничего не можем сделать, это не число"
    assert np>0, "так не бывает"
    import random
    nucl_acid=''
    for i in range(np):
        a = random.randint(1, 4)
        if a==1:
            nucl_acid=nucl_acid+'A'
        elif a==2:
            nucl_acid=nucl_acid+'T'
        elif a==3:
            nucl_acid=nucl_acid+'G'
        else:
            nucl_acid=nucl_acid+'C'
    return nucl_acid
print(nucleotides(g))
