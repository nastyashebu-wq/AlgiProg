# №1
def delit(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "нет"
a = float(input())
b = float(input())
print(delit(a, b))

# №2
try:
    ch = int(input())
    print(ch ** 2)
except ValueError:
    print("Ввести число")

# №3
try:
    f = open("data.txt", "r")
    print(f.read())
    f.close()
except FileNotFoundError:
    print("Нет файла")

# №4
sp = [10, 20, 30]
try:
    print(sp[5])
except IndexError:
    print("Нет в списке")

# №5
sl = {"a": 1, "b": 2}
try:
    print(sl["c"])
except KeyError:
    print("Ошибка")

# №6
try:
    a = float(input())
    b = float(input())
    zn = input()
    if zn == "+":
        print("Результат:", a + b)
    elif zn == "-":
        print("Результат:", a - b)
    elif zn == "*":
        print("Результат:", a * b)
    elif zn == "/":
        print("Результат:", a / b)
    else:
        raise ValueError("Неизвестная операция")
except ZeroDivisionError:
    print("Ошибка: деление на ноль")
except ValueError as e:
    print("Ошибка:", e)

# №7
def prov(voz):
    if voz < 0:
        raise ValueError("Возраст не может быть отрицательным")
    print("Возраст:", voz)
try:
    voz = int(input())
    prov(voz)
except ValueError as e:
    print("Ошибка:", e)

# №8
while True:
    try:
        ch = int(input())
        print("Успешно", ch)
        break
    except ValueError:
        print("Ошибка")
