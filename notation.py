def convert_to_base(number, system_schisl):
    digits = "0123456789ABCDEF" #все из чего может состоять система счисления
    if number < system_schisl: #если число меньше системы счисления то на первом месте будет стоять элемент из digits на месте номера number
        return digits[number]
    return convert_to_base(number // system_schisl, system_schisl) + digits[number % system_schisl] #формула для преобразования числа в произвольную систему счисления
num = int(input("Введите целое число: "))
system_schisl = int(input("Введите систему счисления (от 2 до 16): "))
print(convert_to_base(num, system_schisl))
