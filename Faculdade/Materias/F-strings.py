'''F-strings são strings com funções dentro
Por exemplo: 
'''
Nome = "Vitor"
Altura = 1.80


# print(Nome, "tem", Altura, "de altura",)
# print("Pesa", Peso, "quilos e seu imc é de",)
# print(imc)

'''
Se eu quiser colocar dentro de uma lista (É como se eu criasse uma função DEF), não consigo colocar as funções funcionando
normal como gostaria...
Exemplo:
'''
Linha_01 = Nome, "tem", Altura, "de altura", #O correto é ter aspas no inicio e fim desta lista, mas deixei sem para não dar
#erro no arquivo, e eu conseguir explicar ksks

print(Linha_01)

#Resultado: ('Vitor', 'tem', 1.8, 'de altura')

'''
O certo é colocar tudo oque queremos na lista, sem nenhum tipo de formação (acentuações). #exceto para criar a lista, claro
Exemplo:
'''
Linha_02 = "Nome tem Altura de altura"
print(Linha_02)

#Resultado: Nome tem Altura de altura
'''
Mas colocando o "f" antes de começar um print, consigo aplicar as funções dentro de chaves"{}".
É chamado de "Formatação de Strings". O "f" habilita a possibilidade de usar variáveis dentro do código
Exemplo:
'''
Linha_03 = f"{Nome} tem {Altura} de altura"
print(Linha_03)
#Resultado: Vitor tem 1.8 de altura

'''
Agora, este "1.8" de altura não é o correto. 
Para numeros decimais (float), é necessária uma função para estipular quantos numeros após o ponto você quer que apareça.
A função é a --> :.Xf <--- (X = numero)
Esta função após a lista que possui o numero decimal, vai definir quantos numeros após o ponto você quer que apareça
Exemplo:
'''
Linha_04 = f"{Nome} tem {Altura:.2f} de altura"
print(Linha_04)
#Resultado: Vitor tem 1.80 de altura