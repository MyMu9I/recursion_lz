import random
def permutations(items):
    if len(items) == 0: #если пустой список вернет пустой список
        return [[]]
    spisok = [] #делаем список куда будем все закидывать
    for i in range(len(items)):
        perv = items[i] #берем первым элемент из списка
        ostav = items[:i] + items[i + 1:] #склеиваем остальные элементы без нашего первого эл
        for p in permutations(ostav):
            spisok.append([perv] + p) #склеиваем то число которое стоит на месте значения i с остальными числами
    return spisok
items = []
a=int(input("Введите из скольки чисел состоит список:"))
for i in range(a): #создаем a случайных чисел
    items.append(random.randint(1, 9)) #случайное число от 1 до 9
print(permutations(items))
