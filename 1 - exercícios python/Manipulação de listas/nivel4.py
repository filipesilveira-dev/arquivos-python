# Nível 4: Laços e lógica
# 11. Dada a lista [4, 7, 10, 13, 22, 35, 8], conte quantos números são pares e quantos são ímpares.
# 12. Sem usar max(), encontre o maior valor da lista [14, 3, 27, 9, 21].
# 13. Dada a lista [1, 3, 3, 2, 1, 5, 2, 4], crie uma nova lista sem duplicatas, mantendo a ordem em que os elementos apareceram.
# 14. Dada a lista ["a", "b", "c", "b", "d", "b"]:
# a) verifique se "c" está na lista;
# b) conte quantas vezes "b" aparece;
# c) descubra o índice da primeira ocorrência de "b".

# lista = [4, 7, 10, 13, 22, 35, 8]
# cont_par=0
# cont_impar=0
# for num in lista:
#     if num%2==0:
#         cont_par += 1
#     else:
#         cont_impar =+1

# print(f"A quantidade de números pares é: ", cont_par)
# print(f"A quantidade de números ímpares é: ", cont_impar)

# lista2= [14, 3, 27, 9, 21]
# maior=0
# # print(lista2[0])
# for num in lista2:
#     if num > maior:
#         maior = num
# print(maior)

# lista3= [1, 3, 3, 2, 1, 5, 2, 4]
# sem_duplicatas=[]
# for num in lista3:
#     if num not in sem_duplicatas:
#         sem_duplicatas.append(num)
# print(sem_duplicatas)

lista4= ["a", "b", "c", "b", "d", "b"]

if 'c' in lista4:
    print("A letra 'c' está na lista")
else:
    print("A letra 'c' não está na lista")

cont=0
for letra in lista4:
    if letra == 'b':
        cont += 1
print(f"A quantidade de letras 'b' é: ", cont)

for letra in lista4:
    if letra == 'b':
        print(lista4.index(letra))
        break