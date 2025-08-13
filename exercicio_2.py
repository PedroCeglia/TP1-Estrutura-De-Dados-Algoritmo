cartas = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "VALETE", "DAMA", "REI", "Ás"]

#cartas_desordenadas = [5, 10, "VALETE", 7, 3, 8, "DAMA", 1, 9, "REI", 2, 4, "Ás", 6]

cartas_desordenadas = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, "VALETE", "DAMA", "REI", "Ás"]
cartas_desordenadas.reverse()

def exercicio_2(lista_de_cartas):
	execucoes = 0
	print("ANTES:", lista_de_cartas)
	conversor_de_string(lista_de_cartas, False)
	for i in range(1, len(lista_de_cartas)):
		execucoes += 1
		item_i = lista_de_cartas[i]
		deslocamento = 0
		for j in range(i - 1, -1, -1):
			execucoes += 1
			item_j = lista_de_cartas[j]
			if item_i < item_j:
				lista_de_cartas[j + 1] = item_j
				deslocamento += 1
		lista_de_cartas[i - deslocamento] = item_i
			
				
				
	conversor_de_string(lista_de_cartas, True)
	print("DEPOIS: ", lista_de_cartas)
	print("EXECUÇÕES: ", execucoes)
	print("N: ", len(lista_de_cartas))
	



def conversor_de_string(lista, to_string):
	if to_string:
		for i in range(len(lista)):
			item = lista[i]
			match item:
				case 11:
					lista[i] = "VALETE"
				case 12:
					lista[i] = "DAMA"
				case 13:
					lista[i] = "REI"
				case 14:
					lista[i] = "Ás"
	else:
		for i in range(len(lista)):
			item = lista[i]
			match item:
				case "VALETE":
					lista[i] = 11
				case "DAMA":
					lista[i] = 12
				case "REI":
					lista[i] = 13
				case "Ás":
					lista[i] = 14
exercicio_2(cartas_desordenadas);