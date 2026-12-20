f = open('7.txt', 'r')
sp = f.readlines()
f.close()
s1 = list(map(int, sp[0].split()))
c = s1[1:]
a = list(map(int, sp[1].split()))[1:]
s3 = list(map(int, sp[2].split()))
d = s3[1:]
b = sorted(list(map(int, sp[3].split()))[1:])
e = list(map(int, sp[4].split()))
m = 0
for i in range(len(e)):
    x = e[i]
    for q in a:
        if q < e[i]:
            x = x - 1
    if i == 0:
        m = x
    else:
        m = m * c[i - 1] + x
t = [0] * len(s3)
for i in range(len(s3) - 1, 0, -1):
    t[i] = m % d[i - 1]
    m = m // d[i - 1]
t[0] = m
rez = []
for i in t:
    x = i
    for q in b:
        if q <= x:
            x = x + 1
    rez.append(str(x))
f = open('8.txt', 'w')
f.write(' '.join(rez))
f.close()
