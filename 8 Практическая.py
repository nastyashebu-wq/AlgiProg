f = open('5.txt', 'r')
sp = f.readlines()
f.close()
a, b, c = map(int, sp[0].split())
sx, sy, sz = map(int, sp[1].split())
fx, fy, fz = map(int, sp[2].split())
dx = abs(sx - fx)
dy = abs(sy - fy)
dz = abs(sz - fz)
if (sx == fx == 0) or (sx == fx == a) or (sy == fy == 0) or (sy == fy == b) or (sz == fz == 0) or (sz == fz == c):
    rez = (dx ** 2 + dy ** 2 + dz ** 2) ** 0.5
elif dx == a:
    rez = min((a + sy + fy) ** 2 + dz ** 2, (a + 2 * b - sy - fy) ** 2 + dz ** 2, (a + sz + fz) ** 2 + dy ** 2, (a + 2 * c - sz - fz) ** 2 + dy ** 2) ** 0.5
elif dy == b:
    rez = min((b + sx + fx) ** 2 + dz ** 2, (b + 2 * a - sx - fx) ** 2 + dz ** 2, (b + sz + fz) ** 2 + dx ** 2, (b + 2 * c - sz - fz) ** 2 + dx ** 2) ** 0.5
elif dz == c:
    rez = min((c + sx + fx) ** 2 + dy ** 2, (c + 2 * a - sx - fx) ** 2 + dy ** 2, (c + sy + fy) ** 2 + dx ** 2, (c + 2 * b - sy - fy) ** 2 + dx ** 2) ** 0.5
elif (sx == 0 or sx == a) and (fy == 0 or fy == b) or (sy == 0 or sy == b) and (fx == 0 or fx == a):
    rez = ((dx + dy) ** 2 + dz ** 2) ** 0.5
elif (sx == 0 or sx == a) and (fz == 0 or fz == c) or (sz == 0 or sz == c) and (fx == 0 or fx == a):
    rez = ((dx + dz) ** 2 + dy ** 2) ** 0.5
else:
    rez = ((dy + dz) ** 2 + dx ** 2) ** 0.5
f = open('6.txt', 'w')
f.write(f'{rez:.3f}')
f.close()
