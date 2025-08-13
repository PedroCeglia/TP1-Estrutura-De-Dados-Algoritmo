import random

lista_ordenada = [2, 4, 6, 8, 10, 12, 13]
def exercicio_3(lista, valor_procurado, exec, menor_valor, tamanho_lista_inicial):
	execucoes = exec
	if len(lista) < 1:
		print("LISTA FINAL: ", lista)
		print("VALOR PROCURADO: ", valor_procurado)
		print("EXECUÇÕES: ", execucoes)
		print("N: ", tamanho_lista_inicial)
		print("INDEX: ", "NOT FOUND")
		return
	
	
	print(f"LISTA EXECUÇÃO {execucoes}: ", lista) 
	execucoes += 1
	randon_index = int((len(lista) - 1 + menor_valor) / 2)
	print(randon_index)  
	randon_item = lista[randon_index]

	if randon_item == valor_procurado:
		print("LISTA FINAL: ", lista)
		print("VALOR PROCURADO: ", valor_procurado)
		print("EXECUÇÕES: ", execucoes)
		print("N: ", tamanho_lista_inicial)
		print("INDEX: ", randon_index + menor_valor)

	elif randon_item > valor_procurado:
		exercicio_3(lista[:randon_index], valor_procurado, execucoes, menor_valor, tamanho_lista_inicial)

	elif randon_item < valor_procurado:
		exercicio_3(lista[randon_index + 1:], valor_procurado, execucoes, (randon_index + 1) + menor_valor, tamanho_lista_inicial)


exercicio_3(lista_ordenada, 8, 0, 0, len(lista_ordenada))

