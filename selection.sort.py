numeros = [34, 7, 23, 32, 5, 62, 78, 1, 55, 19, 41, 3, 90, 12, 8]

for i in range(len(numeros)):
    menor = i
    for j in range(i + 1, len(numeros)):
        if numeros[j] < numeros[menor]:
            menor = j

    temp = numeros[i]
    numeros[i] = numeros[menor]
    numeros[menor] = temp

print("Ordenado:", numeros)
