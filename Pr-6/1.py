temp = int(input("Введите температуру: "))
plesure = int(input("Введите верхнее давление: "))
pulse = int(input("Введите пульс (уд/мин): "))

if 36 >= temp <= 37 and 110 >= plesure <= 130 and 60 >= pulse <= 100:
    print("Нормальное состояние")
elif (35 >= temp <= 36 or 37 >= temp <= 38) and (105 >= plesure <= 110 or 130 >= plesure <= 140) and (55 >= pulse <= 60 or 100 >= pulse <= 110):
    print("лёгкое недомогание")
else:
    print("Требуется врач")
