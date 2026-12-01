#PRIMEIRO ARQUIVO, NÃO SEI MUITO BEM COMO FUNCIONA POO, MAS COLOCAREI COMEMTÉRIOS EXPLICANDO O RACIOCÍNIO
import csv


class Leitura():
    def __init__(self):#COLOCO SÓ O SELF, POIS A LEITURA NÃO PRECISARÁ DE OUTROSPARÂMETRP
        self.clientes_str = "dados/clientes.csv"
        self.produtos_str = "dados/produtos.csv"
        self.vendas_str = "dados/vendas.csv"

    def clientes(self):#ENTRA NO CSV DE CLIENTES E EXPÕE AS INFORMAÇÕES
        lista_info =  list()
        with open(self.clientes_str, "r", newline="") as objeto_arquivo:
            objeto_csv = csv.reader(objeto_arquivo, delimiter=";")
            for posi, valor in enumerate(objeto_csv):
                lista_info.append(valor)
            return lista_info

    def produtos(self):#ENTRA NO CSV DE PRODUTOS E EXPÕE AS INFORMAÇÕES
        lista_info =  list()
        with open(self.produtos_str, "r", newline="") as objeto_arquivo:
            objeto_csv = csv.reader(objeto_arquivo, delimiter=";")
            for posi, valor in enumerate(objeto_csv):
                lista_info.append(valor)
            return lista_info

    def vendas(self):#ENTRA NO CSV DE VENDAS E EXPÕE AS INFORMAÇÕES
        lista_info =  list()
        with open(self.vendas_str, "r", newline="") as objeto_arquivo:
            objeto_csv = csv.reader(objeto_arquivo, delimiter=";")
            for posi, valor in enumerate(objeto_csv):
                lista_info.append(valor)
            

obj1 = Leitura()
for c in obj1.clientes():
    print(c)