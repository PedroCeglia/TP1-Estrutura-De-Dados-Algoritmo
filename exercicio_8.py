def exercicio_8(lista):
	esquerda = 0
	direita = len(lista) - 1
	for i in range(len(lista) // 2):
		troca = False

		for j in range(esquerda, direita):
			if lista[j] > lista[j + 1]:
				lista[j], lista[j + 1] = lista[j + 1], lista[j]
				troca = True

		for j in range(direita, esquerda, -1):
			if lista[j - 1] > lista[j]:
				lista[j], lista[j - 1] = lista[j - 1], lista[j]
				troca = True

		esquerda += 1
		direita -= 1
		
		if not troca:
			break

lista_teste = [1432, 545,22,5567,332,5664,256,474,8769,4647,34525,134,3425,52,245,2,3363,245]

exercicio_8(lista_teste)
print(lista_teste)
