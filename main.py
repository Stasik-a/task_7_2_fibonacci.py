n = int(input("Введіть номер числа Фібоначчі (N >= 0): "))

if n < 0:
    print("Помилка: N має бути невід'ємним.")
elif n == 0:
    print("Число Фібоначчі:", 0)
else:
    previous = 0
    current = 1
    index = 1

    # previous = F(index - 1)
    # current = F(index)
    while index < n:
        previous, current = current, previous + current
        index += 1

    print(f"{n}-е число Фібоначчі: {current}")