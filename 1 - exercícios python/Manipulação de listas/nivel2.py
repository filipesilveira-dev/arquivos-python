# Nível 2: Métodos essenciais
# 5. Comece com [1, 2, 3]. Adicione o 4 no final com append, insira o 0 no início com insert e acrescente [5, 6] com extend. Imprima o resultado.
# 6. Dada a lista [10, 20, 30, 40, 50, 20]:
# a) remova a primeira ocorrência de 20 com remove;
# b) remova e imprima o último elemento com pop;
# c) apague o primeiro elemento com del.
# 7. Dada a lista de notas [7.5, 8, 6.5, 9, 10], calcule e imprima a soma, a maior nota, a menor nota e a média.
# 8. Dada a lista [5, 2, 9, 1, 7]:
# a) crie uma nova lista ordenada sem alterar a original (sorted);
# b) ordene a própria lista em ordem decrescente (sort);
# c) inverta a lista com reverse.

#5
list=[1, 2, 3]
list.append(4)
# primeiro argumento é o índice onde será inderido o segundo argumento
list.insert(0,0)
list.extend([5,6])
print(list)

#6
lista=[10, 20, 30, 40, 50, 20]
# remove primeira ocorrência do argumento
lista.remove(20)
# remove e retorna o que foi removido
print(lista.pop(-1))
del lista[0]
print(lista)

#7
notas=[7.5, 8, 6.5, 9, 10]
notas_ordenadas=sorted(notas)
maior_nota=notas_ordenadas[-1]
menor_nota=notas_ordenadas[0]
soma=sum(notas)
media=soma/len(notas)
print(soma)
print(maior_nota)
print(menor_nota)
print(media)

#8
nums=[5, 2, 9, 1, 7]
print(nums)
# cria uma nova lista
nums_ordenados=sorted(nums)
print(nums_ordenados)
# altera a original
nums.sort()
print(nums)
# altera a original
nums.reverse()
print(nums)