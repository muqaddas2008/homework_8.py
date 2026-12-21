import math

def qollash(ls, f):
    new = []
    for i in ls:
        new.append(f(i))
    return new

abs # funksiyani nomi

abs() # funksiyani ishga tushirish


f = abs
ls = [-2,3]
print(qollash(ls, f))
   
