# №1
kniga = {}
kol = int(input('Введите количество учеников: '))
for j in range(kol):
    st = input(f'Введите имя и номер телефона {j + 1} ученика: ')
    im, tel = st.split()
    if im not in kniga:
        kniga[im] = []
    kniga[im].append(tel)
print(kniga)

# №2
sl = {
    'house': 'дом',
    'river': 'река',
    'car': 'машина',
    'cat': 'кот',
    'dog': 'собака'
}
st = input('Введите строку: ')
sp = st.split()
res = []
for el in sp:
    if el in sl:
        res.append(sl[el])
    else:
        res.append(el)
otv = ' '.join(res)
print('Перевод:', otv)

# №3
sp = []
im = input('Введите имя: ')
while im != '':
    if im not in sp:
        sp.append(im)
    im = input('Введите имя: ')
print('Общее число гостей:', len(sp))

# №4
sp = []
st = input('Введите комментарий: ')
while st != '':
    razb = st.split(':')
    im = razb[0]
    if im not in sp:
        sp.append(im)
    st = input('Введите комментарий: ')
print('Общее число уникальных комментаторов:', len(sp))

# №5
sl = {}
st = input('Введите строку (Автор: произведение): ')
while st != '':
    avt, kn = st.split(':')
    avt = avt.strip()
    kn = kn.strip()
    if avt not in sl:
        sl[avt] = []
    sl[avt].append(kn)
    st = input('Введите строку (Автор: произведение): ')
for avt in sl:
    print(avt, ':', sl[avt])

# №6
sl = {}
for el in input('Введите строку с оценками: ').split():
    x = int(el)
    if x in sl:
        sl[x] = sl[x] + 1
    else:
        sl[x] = 1
print(sl)

# №7
sl = {}
for el in input('Введите строку: ').split():
    if el in sl:
        sl[el] = sl[el] + 1
    else:
        sl[el] = 1
rekord = 0
for el in sl:
    if sl[el] > rekord:
        rekord = sl[el]
sp = []
for el in sl:
    if sl[el] == rekord:
        sp.append(el)
sp = sorted(sp)
print('Слово, которое встречается чаще всего:', sp[0])

# №8
st1 = input('Введите первое слово: ')
st2 = input('Введите второе слово: ')
alf1 = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
alf2 = 'abcdefghijklmnopqrstuvwxyz'
sp1 = []
for b in st1:
    if b in alf1:
        k = alf1.index(b)
        sp1.append(alf2[k])
    else:
        sp1.append(b)
sp2 = []
for b in st2:
    if b in alf1:
        k = alf1.index(b)
        sp2.append(alf2[k])
    else:
        sp2.append(b)
if sorted(sp1) == sorted(sp2):
    print('Слова являются анаграммами')
else:
    print('Слова не являются анаграммами')

# №9
kol = int(input('Введите число n: '))
sl = {}
for q in range(kol):
    kl, tov, sht = input('Введите строку (покупатель товар кол-во): ').split()
    if kl not in sl:
        sl[kl] = []
    sl[kl].append(tov)
    sl[kl].append(sht)
for kl in sl:
    print(kl, sl[kl])

# №10
sl = {}
vsego = 0
kol = int(input('Введите число n: '))
for j in range(kol):
    tov, sht = input('Введите строку (товар количество): ').split()
    sht = int(sht)
    vsego = vsego + sht
    if tov not in sl:
        sl[tov] = 0
    sl[tov] = sl[tov] + sht
for tov in sl:
    pr = (sl[tov] / vsego) * 100
    print(tov, sl[tov], round(pr, 1), '%')

# №11
sl = {}
st = input('Введите строку (категория сумма): ')
while st != '':
    kat, sm = st.split()
    sm = int(sm)
    if kat not in sl:
        sl[kat] = []
    sl[kat].append(sm)
    st = input('Введите строку (категория сумма): ')
obsh = 0
k1 = ''
k2 = ''
m1 = -1
m2 = 9999999999999
for kat in sl:
    s = sum(sl[kat])
    obsh = obsh + s
    if s > m1:
        m1 = s
        k1 = kat
    if s < m2:
        m2 = s
        k2 = kat
    print(kat, 'Средние траты:', s / len(sl[kat]))
print('Общая сумма:', obsh)
print('Больше всего потрачено:', k1)
print('Меньше всего потрачено:', k2)
