def exercicio_1(texto):
	return "".join([caracter for caracter in list(texto) if caracter != " "])

novo_texto = exercicio_1("Sitio do pica-pau amarelo \n 2023")
print(novo_texto)