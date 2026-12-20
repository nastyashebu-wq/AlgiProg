# 1.	Смоделировать бросок кубика (1–6) 10 раз и вывести результаты.
# 2.	Сгенерировать список из 20 случайных целых чисел от 10 до 99. Найти их сумму и среднее.
# 3.	Реализовать игру «угадай число»: компьютер загадывает число от 1 до 100, пользователь угадывает, программа подсказывает «больше/меньше».
# 4.	Случайно выбрать победителя из списка студентов (не менее 10 имён).
# 5.	Смоделировать 5 подбрасываний монеты; вывести «Орёл/Решка» и количество выпадений орла.
# 6.	Вывести дату и время сейчас в формате ДД.ММ.ГГГГ ЧЧ:ММ:СС.
# 7.	Определить, сколько дней осталось до ближайшего Нового года (1 января).
# 8.	По введённой дате рождения вычислить возраст человека в полных годах.
# 9.	Вывести, какой сейчас день недели (на русском).
# 10.	По двум датам определить, какая из них раньше и сколько дней между ними.
# 11.	Сгенерировать список дат за последние 7 дней (сегодня и 6 предыдущих) в формате ДД.ММ.
# 12.	Программа «лотерея»: из чисел 1–49 выбрать 6 уникальных (использовать sample), вывести по возрастанию.
# 13.	Смоделировать случайное время в течение суток и определить, к какой части дня оно относится (утро/день/вечер/ночь).
# 14.	Проверить «пароль на надёжность»: длина ≥ 8, есть цифры, строчные и заглавные буквы – с помощью re.
# 15.	Найти в тексте все даты вида ДД.ММ.ГГГГ и заменить их на формат ГГГГ-ММ-ДД.
# 16.	Из строки извлечь все номера телефонов в формате +7-XXX-XXX-XX-XX.
# 17.	Проверить, является ли e-mail корректным по шаблону с re.
# 18.	Генератор случайных паролей с заданной пользователем длиной и обязательным содержанием разных типов символов.
# 19.	Программа «статистика текста»: посчитать количество слов, цифр, знаков препинания (с re.findall).
# 20.	Игра «камень-ножницы-бумага» против компьютера с подсчётом счёта за 5 раундов.
# 21.	Проверить, начинается ли строка с заглавной буквы и заканчивается ли знаком препинания (match, $).
# 22.	Календарь: по месяцу и году вывести все даты этого месяца, приходящиеся на понедельник (datetime + цикл).
# 23.	Разделить текст на предложения с помощью re.split, вывести каждое с новой строки.
# 24.	Смоделировать расписание занятий: случайно расставить 5 предметов по дням недели без пересечений в одном дне.
# 25.	Написать функцию, которая проверяет, является ли строка валидным адресом электронной почты (простейший шаблон: имя@домен.доменная_зона).
# 26.	Найти в тексте все слова, длина которых превышает 10 символов.
# 27.	Проверить, содержит ли строка последовательность из трех и более одинаковых цифр подряд.

import random
import re
from datetime import date, datetime, time, timedelta

# №1
for i in range(10):
    a = random.randint(1, 6)
    print(a)

# №2
a = []
for i in range(20):
    b = random.randint(10, 99)
    a.append(b)
print(a)
summ = sum(a)
srzn = summ/20
print(f"Сумма: {summ}, Среднее значение {srzn}")

# №3
a = random.randint(1, 100)
b = int(input("Угадай число от 1 до 100: "))
while b != a:
    if b < a:
        print("больше")
    if b > a:
        print("меньше")
    b = int(input())
print(f"угадал, это {b}")

# №4
a = list(map(str, input("Введите имена через пробел: ").split()))
if len(a) >= 10:
    pobed = random.choice(a)
    print(f"Победитель - {pobed}")
else:
    print("введено < 10 имен")

# №5
count = 0
a = ['Орел', 'Решка']
for i in range(5):
    c = random.choice(a)
    if c == 'Орел':
        count += 1
    print(c)
print(count)

# №6
q = datetime.now()
print(q.strftime("%d.%m.%Y %H:%M:%S"))

# №7
a = date.today()
b = date(a.year + 1, 1, 1)
c = b - a
print(c.days)

# №8
a, b, c = map(int, input('Введите число месяц год рождения: ').split())
d = date(c, b, a)
q = date.today()
p = q.year - d.year - ((q.month, q.day) < (d.month, d.day))
print(p)

# №9
s = datetime.now().strftime("%A")
if s == "Monday":
  print("Понедельник")
elif s == "Tuesday":
  print("Вторник")
elif s == "Wednesday":
  print("Среда")
elif s == "Thursday":
  print("Четверг")
elif s == "Friday":
  print("Пятница")
elif s == "Saturday":
  print("Суббота")
else:
  print("Воскресенье")

# №10
a, b, c = map(int, input("Введите первую дату гг мм дд: ").split())
d = date(a, b, c)
a1, b1, c1 = map(int, input("Введите вторую дату гг мм дд: ").split())
d1 = date(a1, b1, c1)
if d > d1:
  print(f"Вторая дата раньше на {(d - d1).days} дней")
elif d < d1:
  print(f"Первая дата раньше на {(d1 - d).days} дней")
else:
  print("Даты одинаковые")

# №11
a = []
s = datetime.now()
for i in range(7):
  d = s - timedelta(days=i)
  a.append(d.strftime("%d.%m"))
print(a)

# №12
a = list(range(1, 50))
s = random.sample(a, 6)
print(sorted(s))

# №13
t = time(random.randint(0, 23), random.randint(0, 59), random.randint(0, 59))
print("Случайное время:", t.strftime("%H:%M:%S"))
if 0 <= t.hour < 6:
  print("Ночь")
elif 6 <= t.hour < 12:
  print("Утро")
elif 12 <= t.hour < 18:
  print("День")
else:
  print("Вечер")

# №14
def check_password(x):
  if len(x) < 8:
    return "Слишком короткий"
  if not re.search(r"[A-Z]", x):
    return "Нет заглавной буквы"
  if not re.search(r"[a-z]", x):
    return "Нет строчной буквы"
  if not re.search(r"\d", x):
    return "Нет цифры"
  return "Пароль надёжный"
s = input("Введите пароль: ")
print(check_password(s))

# №15
a = input("Введите текст: ")
b = re.sub(r"\b(\d{2})\.(\d{2})\.(\d{4})\b", r"\3-\2-\1", a)
print(b)

# №16
s = input("Введите текст строки: ")
c = re.findall(r"\+7-\d{3}-\d{3}-\d{2}-\d{2}", s)
print(c)

# №17
def asd(x):
    return bool(re.fullmatch(r"[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}", x))
a = input("Введите email: ")
print(asd(a))

from datetime import date, timedelta
import string

# №18
n = int(input("Введите длину пароля не менее 4: "))
if n < 4:
  print("Длина менее 4 символов")
else:
  parol = [
      random.choice(string.ascii_uppercase),
      random.choice(string.ascii_lowercase),
      random.choice(string.digits),
      random.choice("!@#$%^&*()_+-="),
  ]
  vse = string.ascii_letters + string.digits + "!@#$%^&*()_+-="
  parol += random.choices(vse, k=n - 4)
  random.shuffle(parol)
  print(f"Ваш пароль: {''.join(parol)}")

# №19
s = input("Введите текст: ")
wrd = re.findall(r"\b[а-яА-ЯёЁa-zA-Z]+\b", s)
a = re.findall(r"\d", s)
b = re.findall(r"[.,!?;:\-\"()]", s)
print(f"Слов: {len(wrd)}, цифр: {len(a)}, знаков препинания: {len(b)}")

# №20
opt = ["камень", "ножницы", "бумага"]
us = 0
pc = 0
for i in range(5):
  user = input("Ваш ход (камень/ножницы/бумага): ").lower()
  comp = random.choice(opt)
  print(f"Компьютер выбрал: {comp}")
  if user == comp:
    print("Ничья!")
  elif (
      (user == "камень" and comp == "ножницы")
      or (user == "ножницы" and comp == "бумага")
      or (user == "бумага" and comp == "камень")
  ):
    print("Вы выиграли раунд")
    us += 1
  else:
    print("Компьютер выиграл раунд")
    pc += 1
print(f"Итоговый счёт — Вы: {us}, Компьютер: {pc}")

# №21
s = input("Введите предложение: ")
res = bool(re.match(r"^[А-ЯЁA-Z].*[.!?]$", s))
print(res)

# №22
month, year = map(int, input("Введите месяц и год через пробел: ").split())
c = date(year, month, 1)
while c.month == month:
  if c.weekday() == 0:
    print(c.strftime("%d.%m.%Y"))
  c += timedelta(days=1)

# №23
text = input("Введите текст: ")
s = re.split(r"[.!?]+\s*", text)
for i in s:
  if i:
    print(i)

# №24
sub = ["Математика", "Физика", "Информатика", "История", "Английский"]
days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота"]
days1 = random.sample(days, 5)
for i, s in zip(days1, sub):
  print(f"{i}: {s}")

# №25
def asd(email):
  return bool(re.fullmatch(r"[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}", email))
print(asd(input("Введите e-mail: ")))

# №26
text = input("Введите текст: ")
wrd = re.findall(r"\b[а-яА-ЯёЁa-zA-Z]{11,}\b", text)
print(wrd)

# №27
s = input("Введите строку: ")
d = bool(re.search(r"(\d)\1{2,}", s))
print(d)
