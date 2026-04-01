from mypackage import module1
from mypackage import module2
from random import randint

# ====== MODULE 1 ======
numbers = [randint(1, 100) for _ in range(randint(10, 20))]

module1.write_numbers("mypackage/file1.txt", numbers)

k = randint(2, 10)
print("K =", k)

module1.filter_numbers(
    "mypackage/file1.txt",
    "mypackage/file1_result.txt",
    k
)

print("Исходный файл:")
print(module1.read_file("mypackage/file1.txt"))

print("Результат:")
print(module1.read_file("mypackage/file1_result.txt"))


# ====== MODULE 2 ======
mas = ["Это", "   пример", "   текста   ", "с", "  лишними   пробелами"]

print("\nОчищенный текст:")
print(module2.task2("mypackage/file2.txt", mas))