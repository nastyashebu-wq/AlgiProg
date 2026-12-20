f = open('1.txt', 'r')
sp = f.readlines()
f.close()
sl = {
    'MIX': ('MX', 'XM'),
    'WATER': ('WT', 'TW'),
    'DUST': ('DT', 'TD'),
    'FIRE': ('FR', 'RF')
}
res = []
for i in sp:
    i = i.strip()
    if i == '':
        continue
    kus = i.split()
    kom = kus[0]
    sr = ""
    for q in kus[1:]:
        if q.isdigit():
            sr = sr + res[int(q) - 1]
        else:
            sr = sr + q
    b1, b2 = sl[kom]
    v = b1 + sr + b2
    res.append(v)
f = open("2.txt", "w")
f.write(res[-1])
f.close()
print("Ответ записан в 2.txt")
