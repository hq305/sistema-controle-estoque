import os
import time
import servico
tempo_de_espera = 2



def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def cadastro_produto():
    try:
        produto = input("digite o nome do produto: ")
        preco = float(input('digite o preço do produto: '))
        quantidade = int(input('digite a quantidade do produto: '))
    except ValueError:
        print('Digite um valor válido!')
        time.sleep(tempo_de_espera)
        return
    try:
        servico.cadastrar_produto(produto, preco, quantidade)
        limpar_tela()
        print('produto cadastrado!')

    except ValueError as e:
        limpar_tela()
        print(e)
    input("\nPressione Enter para voltar ao menu...")

    
def listar_produtos():
    produtos_do_banco = servico.listar_produtos()
    limpar_tela()

    if not produtos_do_banco:
        print('Não tem produtos cadastrados')
    else:
        print('===== LISTA DE PRODUTOS =====\n')
        for produto, preco, quantidade, _ in produtos_do_banco:
            print(f'Produto: {produto}')
            print(f'Preço: R${preco:.2f}')
            print(f'Quantidade: {quantidade}')
            print('-' * 25)

    input("\nPressione Enter para voltar ao menu...")


def buscar_produto():
    limpar_tela()
    busca = input("digite o nome do produto: ")
    resultado = servico.buscar_produto(busca)

    limpar_tela()
    if resultado:
        print('produto encontrado!')
        print(f'produto: {resultado[0]}')
        print(f'preco: R${resultado[1]:.2f}')
        print(f'quantidade: {resultado[2]}')
        print()

        input("\nPressione Enter para voltar ao menu...")

    else:
        print('produto nao encontrado!')
        time.sleep(tempo_de_espera)


def adicionar_estoque():
    limpar_tela()
    nome = input('Digite o nome do produto que voce deseja adicionar: ')
    resultado = servico.buscar_produto(nome)

    if not resultado:
        limpar_tela()
        print("produto nao encontrado!")
        time.sleep(tempo_de_espera)
        return

    limpar_tela()
    print('Produto encontrado!')
    print(f'Produto: {resultado[0]}')
    print(f'Estoque atual: {resultado[2]}')
    print()

    try:
        estoque = int(input('digite a quantidade que deseja adicionar: '))
    except ValueError:
        limpar_tela()
        print('Digite um valor válido!')
        time.sleep(tempo_de_espera)
        return
    try:
        atualizado = servico.adicionar_estoque(nome, estoque)
        limpar_tela()
        print('estoque atualizado!')
        print()
        print(f"produto: {atualizado[0]}")
        print(f"estoque: {atualizado[2]}")
        print()
        
    except ValueError as e:
        limpar_tela()
        print(e)
    input("\nPressione Enter para voltar ao menu...")
         
def remover_estoque():
    limpar_tela()
    nome = input('Digite o nome do produto que voce deseja remover: ')
    resultado = servico.buscar_produto(nome)

    if not resultado:
        limpar_tela()
        print("produto nao encontrado!")
        time.sleep(tempo_de_espera)
        return

    limpar_tela()
    print('Produto encontrado!')
    print(f'Produto: {resultado[0]}')
    print(f'Estoque atual: {resultado[2]}')
    print()

    try:
        estoque = int(input('digite a quantidade que deseja remover: '))
    except ValueError:
        limpar_tela()
        print('Digite um valor válido!')
        time.sleep(tempo_de_espera)
        return
    try:
        atualizado = servico.remover_estoque(nome, estoque)
        limpar_tela()
        print('estoque atualizado!')
        print()
        print(f"produto: {atualizado[0]}")
        print(f"estoque: {atualizado[2]}")
        print()
    except ValueError as e:
        limpar_tela()
        print(e)
    input("\nPressione Enter para voltar ao menu...")


def valor_total():
    limpar_tela()
    estoque_total = servico.valor_total()

    print(f"Valor total do estoque: R${estoque_total:.2f}")

    input("\nPressione Enter para voltar ao menu...")


def main():
    servico.criar_tabela()
    while True:
        print('===== SISTEMA DE ESTOQUE =====')
        print('1 - Cadastrar produto')
        print('2 - Listar produtos')
        print('3 - Buscar produto')
        print('4 - Adicionar estoque')
        print('5 - Remover estoque')
        print('6 - Mostrar valor total do estoque')
        print('7 - Sair')

        opcao = input('Escolha uma opcao: ').strip()
        limpar_tela()

        if opcao == '1':
            cadastro_produto()
        elif opcao == '2':
            listar_produtos()
        elif opcao == '3':
            buscar_produto()
        elif opcao == '4':
            adicionar_estoque()
        elif opcao == '5':
            remover_estoque()
        elif opcao == '6':
            valor_total()
        elif opcao == '7':
            print('saindo...')
            time.sleep(tempo_de_espera)
            break
        else:
            print('Opção inválida!')
            time.sleep(tempo_de_espera)

        limpar_tela()


if __name__ == '__main__':
    main()