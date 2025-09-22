text = input("Жолды енгіз: ")
vowels = "аәеёеиіоөұүуыюяАОӘЕЁЕИІОӨҰҮУЫЮЯaeiouAEIOU"
count = 0
for ch in text:
    if ch in vowels:
        count += 1

print("Дауысты әріптердің саны:", count)