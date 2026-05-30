texto = list()

texto.append("Linha 1 - Exemplo")
texto.append("Linha 2 - Persistência de dados")
texto.append("Linha 3 - Python")

arquivo = open("texto.txt", "w", encoding="utf-8")

for linha in texto:
    arquivo.write(linha + "\n")

arquivo.close()

print("Arquivo texto.txt criado com sucesso!")
