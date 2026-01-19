# задача про треугольник
import math
class tri:
    def __init__(self, a,b,c):
        self.__a=a
        self.__b=b
        self.__c=c
        if not (a + b > c and a + c > b and b + c > a):
            raise ValueError('не выполнилось неравенство треугольника, может, это не треугольник?')
    @property
    
def p(self):
        return self.__a+self.__b+self.__c
    @property
    def s(self):
        pp = self.p/2
        return (pp*(pp - self.__a)*(pp-self.__b)*(pp-self.__c))**0.5
    def angles(self): #через теорему косинусов
        cosalpha=(self.__b**2+self.__c**2-self.__a**2)/(2*self.__b*self.__c)
        alpha=math.degrees(math.acos(cosalpha))
        cosbeta=(self.__a**2+self.__c**2-self.__b**2)/(2*self.__a*self.__c)
        beta=math.degrees(math.acos(cosbeta))
        cosgamma=(self.__b**2+self.__a**2-self.__c**2)/(2*self.__b*self.__a)
        gamma=math.degrees(math.acos(cosgamma))
        return alpha, beta, gamma
#что может треугольник
tr1=tri(6, 8, 10)
print('периметр первого треугольника:', tr1.p)
print('площадь первого треугольника:', tr1.s)
print('углы первого треугольника:', tr1.angles())
tr2=tri(7, 11, 11)
print('периметр второго треугольника:', tr2.p)
print('площадь второго треугольника:', tr2.s)
print('углы второго треугольника:', tr2.angles())
tr3=tri(2, 3, 6)
