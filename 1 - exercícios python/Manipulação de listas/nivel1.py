# Nível 1: Criação e acesso

# 1. Crie uma lista com os números 10, 20, 30, 40, 50. Imprima o primeiro e o último elemento.
# 2. Dada a lista ["maçã", "banana", "uva", "laranja", "manga"], imprima o penúltimo elemento usando índice negativo.
# 3. Dada a lista ["azul", "verde", "vermelho", "amarelo"], troque o 3º elemento por "roxo" e imprima a lista.
# 4. Dada a lista [3, 8, 1, 9], imprima o tamanho dela e depois cada elemento em uma linha, usando for

#1
nums=[10,20,30,40,50]
print(nums[0])
print(nums[-1])

#2
fruits=["maçã", "banana", "uva", "laranja", "manga"]
print(fruits[-2])

#3
colors=["azul", "verde", "vermelho", "amarelo"]
colors[2]="roxo"
print(colors)

#4
numbers=[3, 8, 1, 9]
print(len(numbers))
for num in numbers:
    print(num)