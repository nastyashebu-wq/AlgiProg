# №1
def delit(n):
    st = ''
    for j in range(1, n + 1):
        if n % j == 0:
            st = st + str(j) + ' '
    return st
ch = int(input('Введите число: '))
print('Делители:', delit(ch))

# №2
def centr(x1, y1, x2, y2, x3, y3, m1, m2, m3):
    sp = []
    xc = (m1 * x1 + m2 * x2 + m3 * x3) / (m1 + m2 + m3)
    yc = (m1 * y1 + m2 * y2 + m3 * y3) / (m1 + m2 + m3)
    sp.append(xc)
    sp.append(yc)
    print('Координаты:')
    print('x:', sp[0])
    print('y:', sp[1])
x1, y1 = map(int, input('Введите координаты x1 и y1: ').split())
x2, y2 = map(int, input('Введите координаты x2 и y2: ').split())
x3, y3 = map(int, input('Введите координаты x3 и y3: ').split())
m1, m2, m3 = map(int, input('Введите m1, m2, m3: ').split())
centr(x1, y1, x2, y2, x3, y3, m1, m2, m3)

# №3
def otr(sp):
    res = []
    for i in sp:
        if i < 0:
            res.append(i)
    return len(res)
sp1 = [-1, 1, 0, 2, 6, -4]
sp2 = [9, -9, -8, -8, -4, 3]
print('Количество отрицательных элементов списка а:', otr(sp1))
print('Количество отрицательных элементов списка y:', otr(sp2))

# №4
def fakt(ch):
    pr = 1
    for j in range(1, ch + 1):
        pr = pr * j
    return pr
num = int(input('Введите число: '))
print(fakt(num))

# №5
ch = int(input('Введите число: '))
def sumc(x):
    sm = sum(map(int, str(x)))
    return sm
print('Сумма цифр числа -', sumc(ch))

# №6
import math
rad = int(input('Введите радиус: '))
def plosh(x):
    pl = math.pi * x ** 2
    return pl
print('Площадь:', plosh(rad))

# №7
st1 = int(input('Введите сторону а: '))
st2 = int(input('Введите сторону b: '))
def pryam(x, y):
    pl = x * y
    return pl
print('Площадь прямоугольника -', pryam(st1, st2))

# №8
gr = int(input('Введите кол-во градусов Цельсия: '))
def far(x):
    rez = x * 9 / 5 + 32
    return rez
print('Градусы Фаренгейта:', far(gr))

# №9
ch1 = int(input('Введите первое число: '))
ch2 = int(input('Введите второе число: '))
ch3 = int(input('Введите третье число: '))
def sred(a, b, c):
    rez = (a + b + c) / 3
    return rez
print('Среднее арифметическое =', sred(ch1, ch2, ch3))

# №10
st1 = int(input('Введите 1 сторону треугольника: '))
st2 = int(input('Введите 2 сторону треугольника: '))
st3 = int(input('Введите 3 сторону треугольника: '))
def treug(a, b, c):
    if a + b > c and a + c > b and c + b > a:
        return True
    else:
        return False
print(treug(st1, st2, st3))

# №11
sp = []
kol = int(input('Введите количество чисел: '))
for j in range(kol):
    sp.append(int(input(f'Введите {j + 1} число: ')))
def summa(*ch):
    sm = 0
    for el in ch:
        sm = sm + el
    return sm
print(summa(*sp))

# №12
st = input('Введите текст: ')
def norm(tx):
    sl = tx.split()
    res = ' '.join(sl)
    if res != '':
        mal = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
        bol = 'АБВГДЕЁЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ'
        b1 = res[0]
        b2 = b1
        for j in range(len(mal)):
            if mal[j] == b1:
                b2 = bol[j]
                break
        res = b2 + res[1:]
    return res
print(norm(st))

# №13
def prost(gr):
    sp = []
    for j in range(2, gr + 1):
        kol = 0
        for q in range(2, j):
            if j % q == 0:
                kol = kol + 1
        if kol == 0:
            sp.append(j)
    return sp
ch = int(input('Введите число: '))
print(prost(ch))
