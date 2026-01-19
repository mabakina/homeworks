import os
class Seq:
    def __init__(self, seq, name):
        self.seq=seq
        self.name=name
    def getfull(self):
        print(str(self.name), '\n', str(self.seq))
    @property 
    def length(self):
        return len(self.seq)
    @property 
    def type(self):
        s=set(self.name)
        if s == {'A', 'T', 'G', 'C'} or s == {'a', 't', 'g', 'c'}:
            return 'это последовательность ДНК'
        elif s == {'A', 'U', 'G', 'C'} or  s == {'a', 'u', 'g', 'c'}:
            return 'это последовательность РНК'
        else:
            return 'это белковая последовательность'
class FastaReader:
    def __init__(self, fast):
        self.fast=fast
        if os.path.splitext(self.fast)[1]!='.fasta':
            raise ValueError('неподходящий тип файла')
    @property 
    def r(self):
        file = open(self.fast)
        f=''
        for line in file:
            f=f+line
        f.split('>')
        return f
    def readseq(self):
        file = open(self.fast)
        f=''
        for line in file:
            f=f+line
        f.split('>')
        print('введите номер последовательности от 0 до', len(f)-1)
        n=int(input())
        if n<0 or n>len(f):
            raise ValueError('последовательности с таким номером не существует')
        else:
            x=f.split('\n')
            u=x[0]
            v=x[1]
            w=Seq(v, u)
            return w

#демонстрация:
y=FastaReader('/drive/домашки/Homo sapiens CHRM3.fasta')
#print(y.r)
a=y.readseq()
print(a)
print(a.name)
print('длина последовательности равна', a.length)
print(a.type)
