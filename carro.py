# PROVA PRÁTICA – AV1. Enunciado:
#Você foi contratado para desenvolver o sistema de uma empresa de locação de
#veículos. O sistema deve gerenciar os carros que serão alugados. Para isso, use o
#conceito de orientação a objetos, criando uma classe para realizar o controle dos dados.
#Cada carro possui:
# Marca;
# Modelo;
# Placa;
# Valor da diária;
# Quilometragem atual, onde todo veículo cadastrado deve iniciar com quilometragem = 0;
# Disponibilidade (se o carro está disponível para alugar ou não), onde todo veículo cadastrado deve iniciar com disponível = true.
#O sistema deve possuir as seguintes funcionalidades:
# Exibir as informações do veículo de maneira organizada;
# Realizar o aluguel do carro, somente se o carro estiver disponível;
# Realizar a devolução do carro, somente se o carro estiver alugado,sendo que na devolução a quilometragem deve ser atualizada com um valor maior que a quilometragem armazenada atualmente.
#Após criar a classe utilizando a linguagem Python, crie outro arquivo para instanciar a classe e testar os métodos que foram criados. Exemplo de código de teste:

import random
class Carro:

    def __init__(self,marca,modelo,placa,valor):
        self.marca=marca
        self.modelo=modelo
        self.placa=placa
        self.valor=valor
        self.quilometragem_atual=0
        self.disponibilidade=True

    def exibir(self):
        print(f'''Marca:{self.marca}
                  Modelo:{self.modelo}
                  Placa:{self.placa}
                  Valor:{self.valor}
                  Quilometragem atual:{self.quilometragem_atual}
                  Disponibilidade:{self.disponibilidade}''')
        
    def alugar(self):
        if self.disponibilidade == True:
            self.disponibilidade = False
            print(f"O Carro {self.marca} foi reservado com sucesso!")
        else:
            print(f"O Carro {self.marca} já foi alugado!")

    def devolver(self,nova_quilometragem):
        if self.disponibilidade == False:
            if nova_quilometragem > self.quilometragem_atual:
                self.quilometragem_atual = nova_quilometragem
                self.disponibilidade = True
                print(f"O Carro {self.marca} foi devolvido com sucesso!")
            else: 
                print(f"A nova quilometragem deve ser maior que a atual!")
        else:
            print(f"O Carro {self.marca} não pode ser devolvido!")


    def alterar_preco(self,novo_valor):
        self.valor = novo_valor
        print("O valor foi alterado!")