import json

# Calcular valor total de produtos da lista com def e for para percorrer lista, e utilizar o acumalador
def calcular_valor_produto(lista_produtos):
    soma= 0
    for produto in lista_produtos:
        total= produto['preco'] * produto['quantidade']
        soma += total
    return soma

# Função criada para calcular estoque baixo com limite
def calcular_estoque_baixo(lista_produtos, limite):
    estoque_baixo=[]
    for produto in lista_produtos:
        if produto['quantidade'] < limite:
            estoque_baixo.append(produto['nome'])
    return estoque_baixo

def calcular_total_produtos(lista_produtos):
    qtd_total= 0
    for produto in lista_produtos:
        qtd_total += produto ['quantidade']
    return qtd_total

#Criar função de cadastrar produto e criar um novo dicionario e adicionar na lista existente
def cadastrar_produto(lista_produtos, nome, preco, quantidade):
    buscar= buscar_produto(lista_produtos, nome)
    if buscar is not None:
      
        return None
    
    produto_novo= {'nome': nome.strip() ,'preco': preco, 'quantidade': quantidade}
    lista_produtos.append(produto_novo)
    return produto_novo

# Criar funcçao que busca produto e cria paraemetro, percorrendo lista, cria filtro if
# Return com produto que deseja consultar e returm caso n ecxista
def buscar_produto(lista_produtos, nome_busca):
    for produto in lista_produtos:
        if produto['nome'].strip().lower() == nome_busca.strip().lower():
            return produto
    return None

def atualizar_quantidade(lista_produtos, nome_produto, quantidade_alteracao):
    produto= buscar_produto(lista_produtos, nome_produto)
    if produto != None:
        if produto['quantidade'] + quantidade_alteracao < 0:
                return False
        
        produto['quantidade'] += quantidade_alteracao
        return True
    else:
        return False

def remover_produto(lista_produtos, nome_produto):
    produto= buscar_produto(lista_produtos, nome_produto)
    if produto is not None:
        lista_produtos.remove(produto)
        return True
    else: 
        return False


def exibir_relatorio(lista_produtos):
    qtd_lista= len(lista_produtos)
    qtd_produtos= calcular_total_produtos(lista_produtos)
    valor_total= calcular_valor_produto(lista_produtos)
    estoque_baixo= calcular_estoque_baixo(lista_produtos, 5)
    
    
    print(f'Produtos no estoque: {qtd_lista}')
    print(f'Quantidade de produtos em estoque {qtd_produtos}')
    print(f'Valor total de produtos em R${valor_total:.2f}')
    print(f'Produtos com estoque baixo {estoque_baixo}')

def salvar_estoque(lista_produtos):
    with open('estoque.json' ,'w', encoding='utf-8') as arquivo:
        json.dump(lista_produtos, arquivo, indent=4, ensure_ascii= False)

def carregar_estoque():
    try:
        with open('estoque.json', 'r', encoding= 'utf-8') as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return[]

def listar_produto(lista_produtos):
    if len(lista_produtos) == 0:
        print('Produto vazio')
        return
    print('-' * 40 )
    print(f"{'PRODUTO':<20} | {'PREÇO':>10} | {'QTD':>6}")
    print('-' * 40)
    
    for produto in lista_produtos:
        print(f"{produto['nome']:<20} | {produto['preco']:>10.2f} | {produto['quantidade']:>6} ")
    print('-' * 40)

estoque= carregar_estoque()
# Criar um loop com opções para usuário 
while True:
    print('1 - Exibir relatório completo')
    print('2 - Cadastrar novo produto')
    print('3 - Buscar produto')
    print('4 - Atualizar quantidade (entrada/saída)')
    print('5 - Remover produto')
    print('6 - Listar todos os produtos')
    print('0 - Sair')
    
    opcao= input('Escolha uma opção: ')
    if opcao == '0':
        print('Escolheu opção sair do programa!')
        break
    
    elif opcao == '1':
        exibir_relatorio(estoque)
    
    elif opcao == '2':
        try:
            nome_produto_novo= input('Digite o nome: ')
            preco_produto_novo= float(input('Digite o preço: '))
            qtd_produto_novo=  int(input('Digite a nova quantidade: '))
            cadastrado= cadastrar_produto(estoque, nome_produto_novo, preco_produto_novo, qtd_produto_novo)
            if cadastrado is not None:
                salvar_estoque(estoque)
                print('Produto cadastrado com sucesso')
            else:
                print('Produto cadastrado, pode usar opção 4 se deseja alterar')
        except ValueError:
            print('Preço ou a quantidade deve ser um número válido')
    
    elif opcao == "3":
        nome_produto= input('Digite nome do produto que deseja: ')
        resultado= buscar_produto(estoque, nome_produto)
        if resultado != None:
            print(f"Produto: {resultado['nome']} | Preço: R$ {resultado['preco']:.2f} | Estoque: {resultado['quantidade']}")
        else:
            print('Produto não encontrado')
    
    elif opcao == '4':
        try:
            produto_nome= input('Digite o nome: ')
            qtd_produto= int(input('Digite a quantidade (use negativo para saída): '))
            atualizar= atualizar_quantidade(estoque, produto_nome, qtd_produto)
            if atualizar == True:
                print('Produto atualizado')
                salvar_estoque(estoque)
            else:
                print('Produto não encontrado ou estoque insuficiente')
        except ValueError:
            print('Digitou dados errados')
    
    elif opcao == '5':
        nome= input('Digite o nome do produto')
        produto= remover_produto(estoque, nome)
        if produto == True:
            salvar_estoque(estoque)
            print('Produto excluído!')
        elif produto == False:
            print('Produto não encontrado')
    elif opcao == '6':
        listar_produto(estoque)
    
    else:
        print('a opção digitada é inválida.')