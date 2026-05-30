# Script principal conforme trabalho DGT2819
import time

def sort_nativo(lista):
    lista.sort()
    return lista

palavras = []

with open("loremipsum.txt", "r", encoding="utf-8") as f:
    for linha in f:
        palavras.extend(linha.split())

inicio = time.time()
ordenado = sort_nativo(palavras)
fim = time.time()

print("Palavras ordenadas:")
print(ordenado)
print("Tempo:", fim - inicio)

with open("palavras_ordenadas.txt", "w", encoding="utf-8") as f:
    for p in ordenado:
        f.write(p + "\n")
