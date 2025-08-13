def exercicio_6(posicao, ultimo_valor, counter):
	if ultimo_valor >= posicao:
		print(f"POSIÇÃO {counter}: ", ultimo_valor)
		print("COUNTER: ", counter)		
		return
	print(f"POSIÇÃO {counter}: ", ultimo_valor)
	exercicio_6(posicao, ultimo_valor * 2, counter + 1)

exercicio_6(215, 1, 1)

# BigO => O(2**n)
