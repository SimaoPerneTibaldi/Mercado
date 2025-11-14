# =========================
# MERCADINHO DO BAIRRO - FASE 1
# =========================

# =========================

# ESTRUTURAS DE DADOS
# =========================


fornecedores = []  # Lista global de fornecedores
estoque = []       # Lista global de produtos


# =========================
# GERENCIAMENTO DE FORNECEDORES
# =========================


def gerar_id_fornecedor():
    """Gera um ID único para fornecedores."""
    if not fornecedores:
        return 1
    return fornecedores[-1]['id'] + 1


def cadastrar_fornecedor(nome, cnpj, telefone):
    """Cadastra um novo fornecedor."""
    novo_forn = {
        'id': gerar_id_fornecedor(),
        'nome': nome,
        'cnpj': cnpj,
        'telefone': telefone
    }
    fornecedores.append(novo_forn)
    print(f"Fornecedor '{nome}' cadastrado com sucesso!")


def listar_fornecedores():
    """Lista todos os fornecedores cadastrados."""
    print("\n=== FORNECEDORES CADASTRADOS ===")
    if not fornecedores:
        print("Nenhum fornecedor cadastrado.")
        return
    for f in fornecedores:
        print(f"ID: {f['id']} | Nome: {f['nome']} | CNPJ: {f['cnpj']} | Telefone: {f['telefone']}")


def buscar_fornecedor_por_id(id_forn):
    """Busca um fornecedor pelo ID."""
    for f in fornecedores:
        if f['id'] == id_forn:
            return f
    return None


# =========================
# GERENCIAMENTO DE ESTOQUE
# =========================


def gerar_id_produto():
    """Gera um ID único para produtos."""
    if not estoque:
        return 1
    return estoque[-1]['id_produto'] + 1


def adicionar_produto_estoque(nome, preco_venda, quantidade, id_fornecedor):
    """Adiciona produto no estoque (ou soma se já existir)."""
    fornecedor = buscar_fornecedor_por_id(id_fornecedor)
    if not fornecedor:
        print("Erro: Fornecedor não encontrado.")
        return


    # Verifica se produto já existe
    for prod in estoque:
        if prod['nome'].lower() == nome.lower():
            prod['quantidade'] += quantidade
            print(f"Quantidade de '{nome}' atualizada para {prod['quantidade']}.")
            return


    # Se não existir, cria novo produto
    novo_produto = {
        'id_produto': gerar_id_produto(),
        'nome': nome,
        'preco_venda': float(preco_venda),
        'quantidade': int(quantidade),
        'id_fornecedor': id_fornecedor
    }
    estoque.append(novo_produto)
    print(f"Produto '{nome}' adicionado ao estoque com sucesso!")


def listar_estoque():
    """Lista todos os produtos com fornecedor."""
    print("\n=== ESTOQUE ATUAL ===")
    if not estoque:
        print("Estoque vazio.")
        return
    for p in estoque:
        fornecedor = buscar_fornecedor_por_id(p['id_fornecedor'])
        nome_forn = fornecedor['nome'] if fornecedor else "Desconhecido"
        print(f"ID: {p['id_produto']} | Produto: {p['nome']} | Qtd: {p['quantidade']} | "
              f"Preço: R${p['preco_venda']:.2f} | Fornecedor: {nome_forn}")


# =========================
# MÓDULO DE VENDAS
# =========================


def vender_produto(nome_produto, quantidade_vendida):
    """Realiza uma venda e dá baixa no estoque."""
    for p in estoque:
        if p['nome'].lower() == nome_produto.lower():
            if quantidade_vendida <= p['quantidade']:
                p['quantidade'] -= quantidade_vendida
                valor_total = quantidade_vendida * p['preco_venda']
                print(f"Venda realizada: {quantidade_vendida}x {p['nome']} - Total R${valor_total:.2f}")
                return
            else:
                print(f"Erro: Estoque insuficiente de {p['nome']}. "
                      f"Disponível: {p['quantidade']}.")
                return
    print(f"Erro: Produto '{nome_produto}' não encontrado no estoque.")


# =========================
# MENU (EXEMPLO DE USO)
# =========================


def menu():
    while True:
        print("\n=== SISTEMA MERCADINHO DO BAIRRO ===")
        print("1 - Cadastrar fornecedor")
        print("2 - Listar fornecedores")
        print("3 - Adicionar produto ao estoque")
        print("4 - Listar estoque")
        print("5 - Realizar venda")
        print("0 - Sair")
        opc = input("Escolha uma opção: ")


        if opc == '1':
            nome = input("Nome do fornecedor: ")
            cnpj = input("CNPJ: ")
            tel = input("Telefone: ")
            cadastrar_fornecedor(nome, cnpj, tel)
        elif opc == '2':
            listar_fornecedores()
        elif opc == '3':
            nome = input("Nome do produto: ")
            preco = float(input("Preço de venda: "))
            qtd = int(input("Quantidade: "))
            id_forn = int(input("ID do fornecedor: "))
            adicionar_produto_estoque(nome, preco, qtd, id_forn)
        elif opc == '4':
            listar_estoque()
        elif opc == '5':
            nome = input("Nome do produto: ")
            qtd = int(input("Quantidade a vender: "))
            vender_produto(nome, qtd)
        elif opc == '0':
            print("Encerrando sistema...")
            break
        else:
            print("Opção inválida!")


# =========================
# EXECUÇÃO DO SISTEMA
# =========================
if __name__ == "__main__":
    menu()
