# 1. В файле Т1 записана последовательность целых чисел, разделенных пробелами. Написать программу, 
# записывающую в текстовый файл Т2 все положительные числа из Т1. 
# 2. В файле f1 записана последовательность чисел. Сформировать текстовый файл f2, содержащий все
# числа в обратном порядке. 
# 3. В текстовом файле Т1 записана последовательность чисел. Разработать программу, переписывающую 
# в текстовый файл Т2 сначала все положительные числа из Т1, нуль, затем – все отрицательные числа. 
# 4. В текстовом файле F1 дана последовательность целых чисел, разделенных пробелами. Записать в 
# тестовый файл F2 все положительные числа, а в файл F3 - отрицательные числа и нулевые элементы. 
# 5. Сформировать файл из девяти строк, в первой из которых – одна единица, во второй – 
# две двойки,…, в девятой – девять девяток. 
# 6. Даны два файла F1, F2. Сформировать третий файл F, в который сначала записать все элементы 
# файла F1, а затем – элементы файла F2. 
# 7. Элементы каждого из заданных в двух файлах массивов X и Y упорядочены по возрастанию. Объединить
# элементы этих двух массивов в один файл F с упорядочением их по возрастанию. 
# 8. В файле W задан массив из девяти элементов. В новом файле WW сформировать массив, в котором
# каждому элементу будет присвоено значение справа соседнего с ним. Последнему элементу присвоить 
# значение первого. 
# 9. В файле D1 задана квадратная матрица вещественных чисел. Сформировать файл D2, в котором поменять
# местами первую и последнюю строки матрицы. 
# 10. В текстовом файле F подготовить последовательность целых чисел, разделенных пробелами. Написать 
# программу, записывающую в текстовый файл FF все различные значения, встречающиеся в файле F. 
# 11. В файле задана строка текста. Выполнить все циклические сдвиги слов в заданном тексте влево. 
# Каждый полученный при этом текст вывести в другой файл. 
# 12. В файле дан текст из 20 символов. Напечатать сначала все цифры, входящие в него, затем 
# латинские буквы, далее русские буквы и все остальные литеры, сохраняя при этом взаимное расположение
# символов в каждой из четырех групп. Создать четыре новых файла, каждый из которых содержит свою группу символов. 
# 13. Имеется текстовый файл T. Вывести в новый файл и напечатать первую из самых коротких его строк. 
# 14. Имеется текстовый файл, содержащий фразу. Написать программу, которая считывает из файла 
# литеры до первой точки и записывает их (без точки) в другой текстовый файл, формируя в нем строки 
# по 20 символов (в последней строке литер может быть меньше). 

# №1
t1 = open('T1.txt', 'r')
tex = t1.read()
t1.close()
ch = tex.split()
t2 = open('T2.txt', 'w')
for i in ch:
    if int(i) > 0:
        t2.write(i + ' ')
t2.close()

# №2
f1 = open('f1.txt', 'r')
tex = f1.read()
f1.close()
ch = tex.split()
ch.reverse()
f2 = open('f2.txt', 'w')
for i in ch:
    f2.write(i + ' ')
f2.close()

# №3
t1 = open('T1.txt', 'r')
tex = t1.read()
t1.close()
ch = tex.split()
t2 = open('T2.txt', 'w')
for i in ch:
    if int(i) > 0:
        t2.write(i + ' ')
for i in ch:
    if int(i) == 0:
        t2.write(i + ' ')
for i in ch:
    if int(i) < 0:
        t2.write(i + ' ')
t2.close()

# №4
f1 = open('F1.txt', 'r')
sp = f1.read().split()
f1.close()
f2 = open('F2.txt', 'w')
f3 = open('F3.txt', 'w')
for i in sp:
    if int(i) > 0:
        f2.write(i + ' ')
    else:
        f3.write(i + ' ')
f2.close()
f3.close()

# №5
t = open('strok5.txt', 'w')
for i in range(1, 10):
    st = str(i) * i
    t.write(st + '\n')
t.close()

# №6
f1 = open('F1.txt', 'r')
tex1 = f1.read()
f1.close()
f2 = open('F2.txt', 'r')
tex2 = f2.read()
f2.close()
f = open('F.txt', 'w')
f.write(tex1)
f.write(' ')
f.write(tex2)
f.close()

# №7
fy = open('Y.txt', 'r')
texy = fy.read()
fy.close()
fx = open('X.txt', 'r')
texx = fx.read()
fx.close()
st = texx.split() + texy.split()
ch = []
for i in st:
    ch.append(int(i))
ch.sort()
f = open('F.txt', 'w')
for i in ch:
    f.write(str(i) + ' ')
f.close()

# №8
f = open('W.txt', 'r')
ch = f.read().split()
f.close()
f2 = open('WW.txt', 'w')
for i in range(1, len(ch)):
    f2.write(ch[i] + ' ')
f2.write(ch[0])
f2.close()

# №9
f1 = open('D1.txt', 'r')
st = f1.readlines()
f1.close()
for i in range(len(st)):
    st[i] = st[i].strip()
perv = st[0]
st[0] = st[-1]
st[-1] = perv
f2 = open('D2.txt', 'w')
for i in st:
    f2.write(i + '\n')
f2.close()

# №10
f1 = open('F.txt', 'r')
ch = f1.read().split()
f1.close()
uni = []
for i in ch:
    if i not in uni:
        uni.append(i)
f2 = open('FF.txt', 'w')
for i in uni:
    f2.write(i + ' ')
f2.close()

# №11
f1 = open('f1.txt', 'r', encoding='utf-8')
tex = f1.read()
f1.close()
sl = tex.split()
a = len(sl)
for i in range(a):
    perv = sl[0]
    for q in range(a - 1):
        sl[q] = sl[q + 1]
    sl[a - 1] = perv
    sd = str(i + 1) + '.txt'
    f2 = open(sd, 'w', encoding='utf-8')
    for q in sl:
        f2.write(q + ' ')
    f2.close()

# №12
f = open('t12.txt', 'r', encoding='utf-8')
tex = f.read()
f.close()
cif = ''
lat = ''
rus = ''
ost = ''
for i in tex:
    if '0' <= i <= '9':
        cif = cif + i
    elif ('a' <= i <= 'z') or ('A' <= i <= 'Z'):
        lat = lat + i
    elif ('а' <= i <= 'я') or ('А' <= i <= 'Я') or i == 'ё' or i == 'Ё':
        rus = rus + i
    else:
        ost = ost + i
print(cif + lat + rus + ost)
f1 = open('cif.txt', 'w', encoding='utf-8')
f1.write(cif)
f1.close()
f2 = open('lat.txt', 'w', encoding='utf-8')
f2.write(lat)
f2.close()
f3 = open('rus.txt', 'w', encoding='utf-8')
f3.write(rus)
f3.close()
f4 = open('ost.txt', 'w', encoding='utf-8')
f4.write(ost)
f4.close()

# №13
f = open('T.txt', 'r', encoding='utf-8')
sp = f.readlines()
f.close()
kor = sp[0].rstrip('\n')
for i in sp:
    st = i.rstrip('\n')
    if len(st) < len(kor):
        kor = st
print(kor)
f2 = open('T_min.txt', 'w', encoding='utf-8')
f2.write(kor)
f2.close()

# №14
f = open('t14.txt', 'r', encoding='utf-8')
tex = f.read()
f.close()
fr = ''
for i in tex:
    if i == '.':
        break
    fr = fr + i
f2 = open('t14_out.txt', 'w', encoding='utf-8')
for i in range(0, len(fr), 20):
    f2.write(fr[i:i + 20] + '\n')
f2.close()
