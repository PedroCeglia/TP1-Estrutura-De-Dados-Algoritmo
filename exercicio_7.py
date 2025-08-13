def exercicio_7(lista):
	lista_nova = []
	for i in range(len(lista)):
		if lista[i].startswith("a"):
			lista_nova.append(lista[i])
	return lista_nova

# BigO -> O(n) 