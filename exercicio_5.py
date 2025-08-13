def exercicio_5(lista):
	menor_valor_index = 0
	execucoes = 0
	for i in range(1, len(lista)):
		execucoes += 1
		if lista[menor_valor_index] > lista[i]:
			menor_valor_index = i
	print("MENOR VALOR INDEX: ", menor_valor_index)
	print("MENOR VALOR: ", lista[menor_valor_index])
	print("EXECUÇÔES: ", execucoes)
	print("N: ", len(lista))
	print("LISTA: ", lista)

exercicio_5([1,6,3,8,4,3,7,6,5,4,3,2,5,7,8,8,8,44,3,2,1,4,5,7,8,6,5,4])