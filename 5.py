N = int(input("N санын енгіз: "))
fact = 1
for i in range(1, N + 1):
    fact *= i
print(N, "санын факториалы =", fact)