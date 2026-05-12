#o que são variaveis?

# lista = ["Vanessao", "carlota", "Enzo do pix"]

# x = input("Digite seu nome: \n")

# if x in lista:
#     print("Seu nome está na lista!!!")
# else:
#     print("Seu nome não está na lista!!!")
# ----------------------------------------------------------------

#Verificar se o usuario pode votar:

idade = int(input("Digite sua idade: \n"))

if idade >= 16:
    print("Você pode votar!!!")
else:
    print("Você não pode votar!!!")

#______________________________________________________________

minha_garagem = ["BMW", "Mercedes-benz", "Audi", "Aston Martins"]
preço = [35000, 40000, 20000, 80000]

loja = ["Chevy", "Flat", "Peugeot", "Volkswagen", "Lexus", "Ferrari"]
preco_loja = [10000, 500, 1.99, 20000, 60000, 900000]

loja_barato=[]
loja_caro = []

for i in range(len(loja)):
    if preco_loja[i] > 20000:
        carros_caros.append(loja[i])
    else:
        carros_baratos.append(loja[i])

print("Carros barato:", carros_baratos)
print("Carros caros:", carros_caros)