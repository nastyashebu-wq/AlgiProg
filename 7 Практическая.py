f = open('3.txt', 'r')
sp = f.readlines()
f.close()
n = int(sp[0].strip())
k = 1
b = 0
for i in range(1, n + 1):
    kus = sp[i].strip().split()
    zn = kus[0]
    ar = kus[1]
    if zn == '+':
        if ar == 'x':
            k = k + 1
        else:
            b = b + int(ar)
    elif zn == '-':
        if ar == 'x':
            k = k - 1
        else:
            b = b - int(ar)
    elif zn == '*':
        ch = int(ar)
        k = k * ch
        b = b * ch
rez = int(sp[n + 1].strip())
x = (rez - b) // k
f = open('4.txt', 'w')
f.write(str(x))
f.close()
