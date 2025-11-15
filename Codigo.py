#Pedir o numero de atletas e o numero de saltos
numero_atletas = int(input("Digite o número de atletas: "))
numero_saltos = 5

#lista da quantidade de saltos e numero de atletas
nome_atleta = []
saltos = []

#laço de repetiçao para conseguir as informaçoes como nome e os saltos
for i in range(numero_atletas):
    print(f"\n---Atleta {i+1}---")
    nome = str(input("Nome do atleta: "))
    nome_atleta.append(nome)
    add_saltos = []

    for j in range(numero_saltos):
        altura = float(input(f"Digite a altura do {j+1}º salto de {nome}: "))
        add_saltos.append(altura)

    saltos.append(add_saltos)

#lista das medias e do melhor salto
medias = []
melhor_salto = []

#calcular a media e o maior salto
for i in saltos:
    media = sum(i) / len(i)
    medias.append(media)

    maior_salto = max(i)
    melhor_salto.append(maior_salto)

#Exibir os resultados para o usuario 
print("\nResumo dos resultados: ")
for i in nome_atleta:
    local = nome_atleta.index(i)
    print(f"{i} --> Média: {medias[local]:.2f}m \ Melhor salto: {melhor_salto[local]:.2f}m")

#mostrar a maior media junto com o nome do atleta
maior_media = max(medias)
achar = medias.index(maior_media)
print(f"\nO atleta com a melhor média foi {nome_atleta[achar]} ({maior_media:.2f})m.")