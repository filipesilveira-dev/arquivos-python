# Nível 5: List comprehension
# 15. Gere uma lista com os quadrados dos números de 1 a 10.
# 16. Dada a lista [-3, 4, 7, -8, 10, 15, 0], crie uma lista apenas com os números positivos e pares.
# 17. Dada a lista ["python", "java", "c", "javascript", "go"]:
# a) crie uma lista com todas as palavras em maiúsculas;
# b) crie uma lista com o tamanho de cada palavra;
# c) crie uma lista só com as palavras de mais de 4 letras.

#15
lista =list(range(1,11))
dobro =[n*2 for n in lista]
print(lista)
print(dobro)

#16
lista2= [-3, 4, 7, -8, 10, 15, 0]
positivos_e_pares=[n for n in lista2 if n>0 and n%2==0]
print(positivos_e_pares)

#17
lista3=["python", "java", "c", "javascript", "go"]
maiusculas=[palavra.upper() for palavra in lista3]
print(maiusculas)
tamanho=[len(palavra) for palavra in lista3]
print(tamanho)
acima_4=[palavra for palavra in lista3 if len(palavra)>4]
print(acima_4)