n = int(input("Введите количество чисел: "))

numbers = []
for i in range(n):
    num = int(input(f"Введите число {i+1}: "))
    numbers.append(num)

print("Изначальное массив:", numbers)

direction = input("Выберите направления сортировки (asc для возрастания, desc для убывания): ").strip().lower()

for i in range(n):
    for j in range(0, n-i-1):
        if (direction == "asc" and numbers[j] > numbers[j + 1]) or (direction == "desc" and numbers[j] < numbers[j + 1]):
            numbers[j], numbers[j+1] = numbers [j], numbers[j+1]

print("Отсортированный массив:", numbers )
input()