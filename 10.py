numbers = list(map(int, input("Сандарды бос орын арқылы енгіз: ").split()))
x = int(input("Ізделетін X санын енгіз: "))
if x in numbers:
    print(x, "массивтің ішінде бар.")
else:
    print(x, "массивтің ішінде ЖОҚ.")
