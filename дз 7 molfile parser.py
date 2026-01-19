#парсер MOL-файлов
class mol:
    def __init__(self, way):
        self.way=way
        import os
        if os.path.splitext(self.way)[1]!='.mol':
            raise ValueError('неподходящий тип файла')
    @property 
    def molread(self):
        molfile = open(self.way)
        mollines=molfile.readlines()
        return mollines
    def atoms(self):
        molfile = open(self.way)
        counts_string=molfile.readlines()[3].split(' ')
        atom_count=int(counts_string[1]) #количество атомов
        atom_string='' #строка конкретного атома
        atom_list=[] #список всех атомов
        for i in range(4, atom_count+4):
            molfile = open(self.way)
            atom_string=molfile.readlines()[i].split(' ')
            atom_string_clear=[]
            for i in atom_string:
                if i!='':
                    atom_string_clear.append(i)
            atom_list.append(atom_string_clear[3])
        return atom_list
    def bonds(self):
        molfile = open(self.way)

        counts_string=molfile.readlines()[3].split(' ')
        bond_count=int(a[2]) #количество связей
        atom_count=int(counts_string[1])
        ats=self.atoms()
        bond_list=[] #список всех связей
        for j in range(counts_stringtom_count+4, atom_count+bond_count):
            molfile = open(self.way)
            bond_string=molfile.readlines()[j].split(' ')
            atom_string_clear=[]
            for i in bond_string:
                if i!='':
                    atom_string_clear.append(i)
            bond_list.append(str(ats[int(atom_string_clear[0])])+str(ats[int(atom_string_clear[1])]))
        return bond_list
    def valents(self):
        molfile = open(self.way)
        counts_string=molfile.readlines()[3].split(' ')
        atom_count=int(counts_string[1])
        atom_string=''
        valence_list=[] #список всех атомов с валентностями
        for i in range(5, atom_count+5):
            molfile = open(self.way)
            atom_string=molfile.readlines()[i].split(' ')
            atom_string_clear=[]
            for i in atom_string:
                if i!='':
                    atom_string_clear.append(i)
            valence_list.append(str(atom_string_clear[3])+ '~' +str(atom_string_clear[8]))
        return valence_list
    def brutto(self):
        br=self.atoms()
        atoms_set=set(br) #список разных атомов
        brutto_formula='' #тут будет формула
        for i in atoms_set:
            brutto_formula+=i
            count=0 #количество атомов типа i
            for j in br:
                if i==j:
                    count+=1
            brutto_formula+=str(count)
        return brutto_formula
class molcompare:
    def __init__(self, mol1, mol2):
        self.mol1=mol1
        self.mol2=mol2
        if mol1.bonds()==mol2.bonds():
            print('молекулы одинаковые')
        else:
            print('молекулы разные')
theo=mol('/drive/домашки/Theobromine.mol')
#theo.molread
print(theo.atoms())
print(theo.bonds())
#print(theo.valents())
print(theo.brutto())
ade=mol('/drive/домашки/Adenine.mol')
print(molcompare(theo, ade))
