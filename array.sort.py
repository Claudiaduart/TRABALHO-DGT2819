# Ordenação usando método sort()

numeros = [34, 7, 23, 32, 5, 62, 78, 1, 55, 19, 41, 3, 90, 12, 8]

print("Original:", numeros)

numeros.sort()
print("Crescente:", numeros)

numeros.sort(reverse=True)
print("Decrescente:", numeros)

# Array de strings
dados = ["Robson", "1990-01-01", "12345678900", "MG123456"]

print("Original:", dados)

dados.sort()
print("Crescente:", dados)

dados.sort(reverse=True)
print("Decrescente:", dados)
