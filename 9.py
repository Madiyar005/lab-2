numbers = list(map(int, input("Сандарды бос орын арқылы енгіз: ").split()))
total = 0
for num in numbers:
    total += num
print("Массив элементтерінің қосындысы:", total)