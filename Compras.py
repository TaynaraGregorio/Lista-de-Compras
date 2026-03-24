import json
import time
import os

def adicionar_item(compras, item, quantidade):
    compras[item] = quantidade

def remover_item(compras, item):
    if item in compras:
        del compras[item]
    else:
        print(f"Item '{item}' não encontrado na lista de compras.")

def visualizar_lista(compras):
    if not compras:
        print("A lista de compras está vazia.")
    else:
        print("Lista de Compras:")
        for item, quantidade in compras.items():
            print(f"- {item}: {quantidade}")
    print()
    input("Pressione Enter para continuar...")

def salvar_lista(compras, nome_arquivo):
    with open(nome_arquivo, "w") as arquivo:
        json.dump(compras, arquivo)

def carregar_lista(nome_arquivo):
    with open(nome_arquivo, "r") as arquivo:
        return json.load(arquivo)

def gerenciar_compras(compras, nome_arquivo=None):
    while True:
        os.system("cls" if os.name == "nt" else "clear")
        print("1 Adicionar item")
        print("2 Remover item")
        print("3 Visualizar lista")
        print("4 Salvar e sair")
        print("5 Sair sem salvar")
        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            item = input("Digite o nome do item: ")
            quantidade = int(input("Digite a quantidade: "))
            adicionar_item(compras, item, quantidade)
        elif escolha == "2":
            item = input("Digite o nome do item a ser removido: ")
            remover_item(compras, item)
        elif escolha == "3":
            visualizar_lista(compras)
        elif escolha == "4":
            if nome_arquivo is None:
                nome_arquivo = input("Digite o nome do arquivo para salvar a lista: ")
            if not nome_arquivo.endswith(".json"):
                nome_arquivo += ".json"
            salvar_lista(compras, nome_arquivo)
            break
        elif escolha == "5":
            break
        else:
            print("Opção inválida. Tente novamente.")
            time.sleep(1)


def main():
    while True:
        os.system("cls" if os.name == "nt" else "clear") #limpa a tela para melhor visualização do menu
        print("1 Criar uma nova lista de compras")
        print("2 Carregar uma lista de compras existente")
        print("3 Sair")
        escolha = input("Escolha uma opção: ") 

        if escolha == "1":
            compras = {}
            gerenciar_compras(compras)
        elif escolha == "2":
            print("Arquivos disponíveis:")
            arquivos = [arquivo for arquivo in os.listdir() if arquivo.endswith(".json")] #lista os arquivos JSON disponíveis no diretório atual
            if not arquivos:
                print("Nenhum arquivo de lista de compras encontrado.")
                time.sleep(2)
                continue #volta para o menu principal se não houver arquivos disponíveis
            else:
                for i, arquivo in enumerate(arquivos, start=1):
                    print(f"{i}. {arquivo}")
                escolha = int(input("Escolha uma lista para carregar (0 se nenhuma): "))
                if escolha == 0: 
                    continue
                if escolha < 0 or escolha > len(arquivos):
                    print("Opção inválida. Tente novamente.")
                    time.sleep(1)
                    continue

                compras = carregar_lista(arquivos[escolha - 1])
                gerenciar_compras(compras, arquivos[escolha - 1])
        elif escolha == "3":
            break
        else:
            print("Opção inválida. Tente novamente.")
            time.sleep(1)

        
        

if __name__ == "__main__":
    main()