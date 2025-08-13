def exercicio_7(lista):
	lista_nova = []
	for i in range(len(lista)):
		if lista[i].startswith("a"):
			lista_nova.append(lista[i])
	print(lista_nova)
	return lista_nova

lista_nova = ["amora", "Banana", "ameixa", "Maca", "Peira", "Abacaxi"]
exercicio_7(lista_nova)
# BigO -> O(n) 