numeros = [5,24,765,23,9,34]
s = numeros[0]
b = numeros[0]
for num in numeros:
    if num < s:
        s = num
    if num > b:
        b = num

print("Smallest:", s)
print("Biggest:", b)

