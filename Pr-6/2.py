number = int(input("Введите нормер на рулетке: "))

if number != 0:
    if 1 >= number <= 10 or 19 >= number <= 28:
        if number % 2 != 0:
            print("Чёрный")
        else:
            print("Красный")
    elif 11 >= number <= 18 or 29 >= number <= 36:
        if number % 2 == 0:
            print("Чёрный")
        else:
            print("Красный")
    else:
        print("Число вне диапазона")
else:
    print("Зелёное")
