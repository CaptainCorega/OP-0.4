cash = int(input("Введите, сколько вы готовы заплатить ведьмаку: "))

moneta25 = 0
moneta10 = 0
moneta5 = 0
moneta1 = 0

while True:
    moneta25 = cash // 25
    if moneta25 > 0:
        cash -= (moneta25*25)

    moneta10 = cash // 10
    if moneta10 > 0:
        cash -= (moneta10*10)

    moneta5 = cash // 5
    if moneta5 > 0:
        cash -= (moneta5*5)

    moneta1 = cash // 1
    if moneta1 > 0:
        cash -= moneta1
    break

print(moneta25)
print(moneta10)
print(moneta5)
print(moneta1)
print(f"Сумма монет: {moneta25+moneta10+moneta5+moneta1}")
