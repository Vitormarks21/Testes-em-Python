#A função "DEF" é palavra utilizada para CRIAR funções (como if, else, mas da forma que vc quiser)
'''
Ex:

def saudacao ():
    print("Olá, Vitor!")

saudacao()
'''
#Oque houve aqui:
#def: informa para o Python que eu estou criando uma função
#saudacao: é o nome da função
#(): espaço onde posso colocar informações que a função receberá
#: : indica o início do bloco da função
#print: é a instrição que será executada

'''E por último:'''

#saudação()

#Essa linha é responsável por chamar a função, mandar executá-la.






def verificar_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False

verificar_par(4)