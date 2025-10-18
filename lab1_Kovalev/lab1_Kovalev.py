# -*- coding: cp1251 -*-

print ("Введіть значення температури через пробіл. Максимум 48")
imp_temperature = input("Задані значення: ").strip()
split_temperature = imp_temperature.split()
if len(split_temperature) > 48:
    print("Ви ввели забагато значень, максимум 48!")
    exit()
if len(split_temperature) == 0:
    print("Не введено жодного значення!")
    exit()

temperatures = []

for a in split_temperature:
    temp_final = a.replace("-", "", 1).replace("-", "", 1)
    if temp_final.isdigit():
        val = float(a)
        if -40 < val <40:
            temperatures.append(val)
        else:
            print(f"'{a}' є занабто величик/маленьким числом. Максимільні значення температура від -40 до 40")
    else:
        print(f"'{a}' не є числом і буде пропущене")

if len(temperatures) == 0:
    print("Всі введені вами числа некоректні")
    exit()
else:
    print("Всі введені вами коректні значення:" , temperatures)

print("Введіть час у який проводився вимір температури у форматі година:хвилина")
input_time = input("Час вимірювань: ").strip()
time_split = input_time.split()
time = []
for a in time_split:
    if ":" in a:
        parts = a.split(":")
        if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            hour = int(parts[0])
            minute = int(parts[1])
            if 0<= hour <= 24 and 0<= minute <= 59:
                if hour == 24 and minute == 0:
                    print(f"'{a}' не є коректним значенням ура")
                else:
                    time.append(a)
            else:
                print(f"'{a}' не є коректним значенням")
        else:
            print(f"'{a}' має неправильний формат")
    else:
        print(f"'{a}' не містить двокрапу, формат введенго числа не вірний")

if len(temperatures) > len(time):
    print("Значень температури більше, ніж вимірів часу")
    exit()
else: 
    if len(temperatures) < len(time):
        print("Значень часу більше, ніж значень температури")
        exit()

data = {}
for a in range(len(temperatures)):
    data[time[a]] = temperatures[a]

values = list(data.values())
keys = list(data.keys())

avg_temperature = sum(values) / len(values)
max_temperature = max(values)
min_temperature = min(values)
positiv = sum(1 for a in values if a >= 0)
negative = sum(1 for a in values if a < 0)
changes = []
for a in range(1, len(values)):
    difference = abs(values[a] - values[a-1])
    if difference > 7:
        changes.append((keys[a-1], keys[a], difference))

print("Результати аналізу температур")
for t,v in data.items():
    print(f"{t:>6} -> {v:>6.1f}")
print("Введено значень ", len(values))
print(f"Седерня температура = {avg_temperature}")
print(f"Максимальна температура = {max_temperature}")
print(f"Мінімальна температура = {min_temperature}")
print(f"Кількість додаткових значень = {positiv}")
print(f"Кількість негативних значень = {negative}")
if changes:
    print("Разкі зміни температури (більше 7 градусів):")
    for a, b, c in changes:
        print(f"Значення {a} та {b}. Зміна на {c:.1f}")
else:
    print("Змін температури не виявлено")