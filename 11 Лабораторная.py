# №1
sp1 = [-4, 15, 8, -2, 19, -7]
sp2 = [11, 6, -12, 3, 24, 9]
k1 = len(list(filter(lambda x: x < 0, sp1)))
k2 = len(list(filter(lambda x: x < 0, sp2)))
print(k1)
print(k2)

# №2
from math import *
rad = int(input())
pl = lambda r: pi * r ** 2
print(pl(rad))

# №3
sp = ["   Книга интересная   ", "   Река глубокая   ", "   Ветер свежий   "]
rez = list(map(lambda x: " ".join(x.split()), sp))
print(rez)

# №4
sp = ["книга", "река", "лес", "дорога", "ветер"]
rez = list(filter(lambda x: len(x) % 2 == 0, sp))
print(rez)

# №5
sp = [("Иван", 25), ("Петр", 20), ("Александр", 30)]
rez = sorted(sp, key=lambda x: x[1])
print(rez)

# №6
sp = ["книга", "река", "лес", "дорога", "ветер"]
rez = sorted(sp, key=lambda x: len(x))
print(rez)

# №7
sp = [("Иван", 25), ("Петр", 20), ("Александр", 25), ("Виктор", 20)]
rez = sorted(sp, key=lambda x: (x[1], x[0]))
print(rez)

# №8
sp = [4.1839214, 7.9261538, 63.4812953, 28.3547198]
rez = list(map(lambda x: round(x, 3), sp))
print(rez)

# №9
sp = [{"name": "Иван", "score": 85}, {"name": "Петр", "score": 90}, {"name": "Анна", "score": 95}, {"name": "Мария", "score": 78}]
rez = list(map(lambda x: x["score"], sp))
print(rez)

# №10
sp = [(12, 19.4), (8, 14.7), (25, 33.1), (4, 11.2), (8, 12.9)]
t = sorted(sp, key=lambda x: x[0])
v = sorted(sp, key=lambda x: x[1])
print(t)
print(v)

# №11
sp = [12, 15, 25, 30, 40, 45, 60, 80, 90]
rez = list(filter(lambda x: x % 3 == 0 and x % 5 == 0, sp))
print(rez)

# №12
sp = ["книга", "река", "лес", "дорога", "ветер"]
rez = sorted(sp, key=lambda x: (len(x), x))
print(rez)

# №13
gr = [0, 15, 25, 35, 45, 60]
fr = list(map(lambda c: c * 1.8 + 32, gr))
print(fr)
