cell_one_x, cell_one_y = map(int, input("Введите координаты первой клетки: ").split())
cell_two_x, cell_two_y = map(int, input("Введите координаты второй клетки: ").split())

if (cell_one_x + cell_one_y) % 2 == (cell_two_x + cell_two_y) % 2:
    print("YES")
else:
    print("NO")
