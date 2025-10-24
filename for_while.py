import random

#Выведи на экран все числа от 1 до 10 с помощью цикла for.
for i in range(1, 10 + 1):
    print(i)

#Попроси пользователя ввести число N.
#Вычисли сумму всех чисел от 1 до N включительно и выведи результат.
n = int(input("Enter a number: "))
sum = 0
for i in range(1, n + 1):
   sum += i
   print("sum is: ", sum)

#Попроси ввести число и выведи таблицу умножения для него (от 1 до 10).
a = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{a} x {i} = {a * i}")

#Сделай цикл while, который выводит числа от 10 до 1, а затем сообщение “Старт!”.
b = 10
while b > 0:
    print(b)
    b -= 1
print("Старт")

#Попроси пользователя ввести два числа — начало и конец диапазона.
#Посчитай, сколько чётных чисел в этом диапазоне.
first_number = int(input("Enter a number: "))
second_number = int(input("Enter another number: "))
count = 0
for i in range(first_number, second_number+ 1):
    if i % 2 == 0:
        count += 1
print("Кол-во четных чисел", count)

#Напиши программу, где компьютер загадывает число от 1 до 10.
#Пользователь должен отгадать его, вводя числа в цикле while, пока не угадает.
secret_number = random.randint(1, 10)
guess = 0
while guess != secret_number:
    guess = int(input("Угадай число: "))
    if guess == secret_number:
        print("Ты угадал!")
    elif guess < secret_number:
        print("Число маленькое")
    elif guess > secret_number:
        print("Число большое")
    else:
        print("чтото странное")

#Попроси ввести число n.
#Вычисли его факториал (n!) с помощью цикла for.
n = int(input("Enter a number: "))
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"Факториал {n} = {factorial}")

#Попроси пользователя ввести целое число.
#Найди и выведи сумму всех его цифр.
number = int(input("Enter a number: "))
sum_digits = 0
while number > 0:
    sum_digits += number % 10
    number //= 10
print("Сумма цифр:", sum_digits)

#Выведи на экран треугольник из символов *, используя вложенный цикл.
n = int(input("Enter a number: "))
for i in range(1, n + 1):
    for j in range(i):
        print("*", end=" ")
    print()

#Составь цикл, который задаёт пользователю 5 случайных примеров на сложение.
#После каждого ответа программа говорит “Верно!” или “Ошибка!”.
#После 5 вопросов — показывает количество правильных ответов.
correct_count = 0
for i in range(5):
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    answer = int(input(f"Солько будет {a} + {b}? "))
    if answer == a + b:
        print("Верно")
        correct_count += 1
    else:
        print(f"Ошибка, правильный ответ будет {a + b}")
print("Количество правильных ответов ", correct_count)

