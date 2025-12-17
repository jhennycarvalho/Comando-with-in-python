try:
    with open("arquivo2.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("Exemplo usando with com tratamento de erro.")
    print("Arquivo criado com sucesso!")
except Exception as erro:
    print("Erro:", erro)
