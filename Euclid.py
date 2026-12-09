def nod(num1, num2):
    num1 = abs(num1)
    num2 = abs(num2)
    if num2 == 0:
        return num1
    ost = num1 % num2
    return nod(num2, ost)
num1=int(input("Введите первое число:"))
num2=int(input("Введите второе число:"))
print(nod(num1,num2))
