# Nível 6: Listas aninhadas (matrizes)
# Use a matriz m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]].
# 18. Imprima a matriz linha por linha e calcule a soma da diagonal principal.
# 19. Crie a matriz transposta (linhas viram colunas).
# 20. Calcule a soma de cada linha e a soma de cada coluna.

m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for linha in m:
    print(linha)

soma_diagonal=sum(m[i][i] for i in range(len(m)))

print(soma_diagonal)
print(len(m))