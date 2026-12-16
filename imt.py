
try:
    weight = float(input("Введите вес (кг): "))
    height = float(input("Введите рост (см): "))

    if weight <= 0 or height <= 0:
        print("Ошибка! Вес и рост должны быть больше нуля.")

    else:
        height = height / 100

        imt = weight / (height ** 2)

        print("Ваш ИМТ:", round(imt, 2))

        if imt < 18.5:
            print("Недостаточный вес")
        elif imt < 25:
            print("Нормальный вес")
        elif imt < 30:
            print("Избыточный вес")
        else:
            print("Ожирение")

except ValueError:
    print("Ошибка! Введите числовые значения.")
