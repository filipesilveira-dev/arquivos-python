# Nível 3: Fatiamento e cópia
# 9. Dada letras = list("abcdefghij"), use fatiamento para obter:
# a) as 3 primeiras letras;
# b) as 3 últimas;
# c) as letras de dois em dois;
# d) a lista invertida;
# e) do índice 2 até o 5 (inclusive).
# 10. Faça a = [1, 2, 3] e b = a. Adicione 4 em b e imprima a. Explique o que aconteceu. Depois crie uma cópia verdadeira com c = a.copy(), adicione 5 em c e mostre que a não mudou.

letras = list("abcdefghij")

print(letras[0:3])
print(letras[-3:])
print(letras[::2])
print(letras[::-1])
print(letras[2:6])

a = [1, 2, 3] 
b = a
b.append(4)
print(b)
print(a)

c=a.copy()
c.append(5)
print(c)