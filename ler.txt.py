arquivo = open("loremipsum.txt", "r", encoding="utf-8")

conteudo = arquivo.read()
print("Conteúdo completo:")
print(conteudo)

arquivo.seek(0)
print("\nPrimeira linha:")
print(arquivo.readline())

arquivo.seek(0)
print("\n3 primeiros caracteres:")
print(arquivo.read(3))

arquivo.close()

print("\nUsando with:")
with open("loremipsum.txt", "r", encoding="utf-8") as f:
    print(f.read())
