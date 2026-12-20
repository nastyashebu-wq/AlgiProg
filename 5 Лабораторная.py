# №1
n = int(input('Введите количество элементов списка X: '))
X = []
for i in range(n):
    d = int(input(f'Введите {i+1} число списка: '))
    X.append(d)
M = int(input('Введите число М: '))
Y = [l for l in X if abs(l) > M]
print('Число М:', M)
print('Исходный список X:', X)
print('Новый список Y:', Y)

# №2
a = []
n = 15
for i in range(n):
    d = int(input(f'Введите {i+1} число списка: '))
    a.append(d)
k = 0
for p in a:
    if p < 0:
        k = k + 1
maxx = 0
o = 0
for s in a:
    if s < 0:
        o = o + 1
        if o > maxx:
            maxx = o
    else:
        o = 0
print('Количество отрицательных чисел списка:', k)
print('Максимальное число подряд идущих отрицательных чисел:', maxx)

# №3
X = []
n = 15
for i in range(n):
    a = int(input(f'Введите {i+1} число: '))
    X.append(a)
maxx = max(X)
k = X.count(maxx)
print('Количество чисел с наибольшим значением:', k)

# №4
a = []
b = []
n = int(input('Введите количество товаров: '))
for i in range(n):
    p = int(input(f'Введите цену на {i+1} товар: '))
    a.append(p)
x = int(input('Введите число X: '))
for l in a:
    if l < x:
        o = 0.97 * l
        b.append(o)
    else:
        o = l * 0.95
        b.append(o)
print('Максимальная цена:', max(b))
print('Минимальная цена:', min(b))

# №5
a = []
n = int(input('Введите количество элементов: '))
for i in range(n):
    x = int(input(f'Введите {i+1} число: '))
    a.append(x)
o = max(a)
print('Максимальный элемент:', o)
print('Массив наоборот:', a[::-1])

# №6
s = 0
D = []
n = int(input('Введите количество элементов: '))
for i in range(n):
    x = int(input(f'Введите {i+1} число: '))
    D.append(x)
for i in range(n):
    if i % 2 != 0:
        s = s + D[i]
print('Введенный список:', D)
print('Сумма чисел с нечетными индексами:', s)

# №7
a = []
n = int(input('Введите количество элементов списка: '))
for i in range(n):
    x = int(input(f'Введите {i+1} число: '))
    a.append(x)
c = 0
d = []
for o in range(len(a)):
    for j in range(o + 1, len(a)):
        if a[o] == a[j]:
            if a[o] not in d:
                print('Повторяющийся элемент:', a[o])
                d.append(a[o])
                c = 1
if c == 0:
    print('Повторяющихся чисел нет')

# №8
t = input('Введите текст: ')
print('Количество букв т =', t.count('т') + t.count('Т'))

# №9
t = input('Введите знаки: ')
r = ''
c = 0
for s in t:
    if s == '(':
        c = 1
    if s == ')':
        c = 0
    if c == 1:
        r = r + s
print(r[1:])

# №10
t = input('Введите строку: ')
s = t.split()
r = []
for i in s:
    w = i.strip('.,!?;:')
    if len(w) > 0 and w[-1] == 'я':
        r.append(w)
print(r)

# №11
r = []
a = []
t = input('Введите строку: ')
s = t.split()
for i in s:
    w = i.strip('.,!?;:')
    if len(w) > 0:
        if w[0] == 'а' or w[0] == 'А':
            a.append(w)
        if w[-1] == 'я':
            r.append(w)
print('Слова, начинающиеся на а:', a)
print('Слова, оканчивающиеся на я:', r)

# №12
maxx = 0
c = 0
t = input('Введите строку: ')
for i in t:
    if i == 'н':
        c = c + 1
        if c > maxx:
            maxx = c
    else:
        c = 0
r = t.replace('!', '.')
print('Максимальная последовательность н:', maxx)
print('Строка с заменой:', r)

# №13
c = 0
t1 = input('Введите текст: ')
t = t1.split()
n = input('Введите слово для поиска: ')
for i in t:
    if i == n:
        c = c + 1
print(f'Слово {n} встречается в тексте {c} раз')

# №14
r = []
t = input('Введите 20 символов: ')
for i in t:
    if i in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz':
        r.append(i)
print(r)

# №15
a = 0
b = 0
t = input('Введите текст: ')
for i in t:
    if i == 'a' or i == 'A':
        a = a + 1
    if i == 'b' or i == 'B':
        b = b + 1
print('Количество букв a:', a)
print('Количество букв b:', b)

# №16
a = []
t = input('Введите последовательность букв: ')
for i in range(len(t)):
    if t[i] == 'я' or t[i] == 'Я':
        a.append(i + 1)
print('Порядковый номер я:', a)

# №17
s = input('Введите текст: ')
a = []
b = 'abcdefghijklmnopqrstuvwxyzабвгдеёжзийклмнопрстуфхцчшщъыьэюя'
for i in s:
    if i in b and i not in a:
        a.append(i)
a = sorted(a)
r = ''.join(a)
print(r)

# №18
t = input('Введите последовательность: ')
if t == t[::-1]:
    print('Строка симметрична')
else:
    print('Строка не симметрична')

# №19
s = input('Введите текст: ')
k = ''
for i in range(len(s)):
    if not (i > 0 and s[i] == 'b' and s[i - 1] == 'c'):
        k = k + s[i]
print('Новый текст:', k)

# №20
r = []
t = input('Введите текст: ')
for i in range(len(t)):
    if t[i] in 'aeiouyAEIOUYаеёиоуыэюяАЕЁИОУЫЭЮЯ':
        r.append(i + 1)
print('Номера позиций гласных букв:', r)

# №21
t = input('Введите текст из 60 символов: ')
r = ''
for s in t:
    if s not in r:
        r = r + s
print('Результат:', r)

# №22
s = input('Введите строку (в конце точка): ')
if len(s) > 0 and s[-1] == '.':
    s = s[:-1]
w = s.split()
c = 0
for v in w:
    if len(v) % 2 == 0:
        c = c + 1
print('Количество слов с четным числом символов:', c)

# №23
t1 = input('Введите текст: ')
t = t1.split()
if len(t) > 1:
    t[0], t[-1] = t[-1], t[0]
r = ' '.join(t)
print('Результат:', r)

# №24
s = input('Введите последовательность: ')
if len(s) > 0 and s[-1] == '.':
    s = s[:-1]
w = s.split(',')
w = w[::-1]
r = ','.join(w) + '.'
print('Результат:', r)

# №25
s = input('Введите текст из цифр и букв: ')
n = len(s)
b = 0
d = 0
h = 0
for c in s:
    if c == '0' or c == '1':
        b = b + 1
    if '0' <= c <= '9':
        d = d + 1
    if ('0' <= c <= '9') or ('a' <= c <= 'f') or ('A' <= c <= 'F'):
        h = h + 1
if n > 0 and b == n:
    print('Двоичная система')
elif n > 0 and d == n:
    print('Десятичная система')
elif n > 0 and h == n:
    print('Шестнадцатеричная система')
else:
    print('Не соответствует ни одной из систем')

# №26
t = input('Введите текст: ')
w = t.split()
for x in w:
    r = ''
    for c in x:
        r = c + r
    if x == r:
        print('Палиндром:', x)

# №27
s = input('Введите текст: ')
n = int(input('Введите число n: '))
a = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
r = ''
for c in s:
    p = 0
    f = 0
    for x in a:
        if x == c:
            f = 1
            break
        p = p + 1
    if f == 1:
        p = (p + n) % 33
        o = 0
        for x in a:
            if o == p:
                r = r + x
                break
            o = o + 1
    else:
        r = r + c
print('Результат:', r)

# №28
s = input('Введите текст: ')
s = s.split('.')[0]
w = s.split(',')
l = ''
m = ''
for r in w:
    if l != '' and m != '':
        if l == r:
            print('Слово:', m)
    l = m
    m = r
