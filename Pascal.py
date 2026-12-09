def pascal_triangle(n):
    if n <= 0: #если строк нету то выводим пустой список
        return []
    if n == 1: #если строка одна то она будет состоять только из единицы
        return [[1]]
    treug = pascal_triangle(n - 1) #предпоследняя строка
    prev_row = treug[-1] #последняя построенная строка
    #делаем новую строку которая начинается и заканчивается с 1,а между ними складываем соседние эл предыдущей строки
    new_row = [1]
    for i in range(len(prev_row) - 1):
        new_row.append(prev_row[i] + prev_row[i + 1])
    new_row.append(1)
    treug.append(new_row)
    return treug
n = int(input("Введите кол-во строк треугольника: "))
result = pascal_triangle(n)
for row in result:
    print(row)
