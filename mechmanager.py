import json
import os

ARQUIVO_DADOS = "dados_mechmanager.json"

clientes = []
veiculos = []
ordens = []


# -------------------- Persistência --------------------

def salvar_dados():
    dados = {
        "clientes": clientes,
        "veiculos": veiculos,
        "ordens": ordens
    }

    try:
        with open(ARQUIVO_DADOS, "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, ensure_ascii=False, indent=4)
    except OSError:
        print("\nErro: não foi possível salvar os dados.")


def carregar_dados():
    if not os.path.exists(ARQUIVO_DADOS):
        return

    try:
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        clientes.extend(dados.get("clientes", []))
        veiculos.extend(dados.get("veiculos", []))
        ordens.extend(dados.get("ordens", []))
    except (OSError, json.JSONDecodeError):
        print("Aviso: não foi possível carregar os dados. Iniciando sem registros.")


# -------------------- Funções auxiliares --------------------

def proximo_id(registros):
    maior_id = 0

    for registro in registros:
        if registro["id"] > maior_id:
            maior_id = registro["id"]

    return maior_id + 1


def ler_texto(mensagem):
    while True:
        valor = input(mensagem).strip()

        if valor:
            return valor

        print("Esse campo é obrigatório.")


def ler_numero(mensagem, minimo=0.0):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))

            if valor >= minimo:
                return valor

            print(f"Informe um valor maior ou igual a {minimo}.")
        except ValueError:
            print("Digite um número válido.")


def ler_inteiro(mensagem, minimo=1):
    while True:
        try:
            valor = int(input(mensagem))

            if valor >= minimo:
                return valor

            print(f"Informe um número inteiro maior ou igual a {minimo}.")
        except ValueError:
            print("Digite um número inteiro válido.")


def formatar_dinheiro(valor):
    return f"R$ {valor:.2f}".replace(".", ",")


def buscar_por_id(registros, identificador):
    for registro in registros:
        if registro["id"] == identificador:
            return registro

    return None


def pausar():
    input("\nPressione ENTER para continuar...")


def titulo(texto):
    print("\n" + "=" * 55)
    print(texto.center(55))
    print("=" * 55)


# -------------------- Clientes --------------------

def listar_clientes():
    titulo("CLIENTES CADASTRADOS")

    if not clientes:
        print("Nenhum cliente cadastrado.")
        return

    for cliente in clientes:
        print(
            f"ID: {cliente['id']} | "
            f"Nome: {cliente['nome']} | "
            f"Telefone: {cliente['telefone']}"
        )


def cadastrar_cliente():
    titulo("CADASTRAR CLIENTE")

    nome = ler_texto("Nome: ")
    telefone = ler_texto("Telefone: ")

    cliente = {
        "id": proximo_id(clientes),
        "nome": nome,
        "telefone": telefone
    }

    clientes.append(cliente)
    salvar_dados()

    print(f"\nCliente {nome} cadastrado com sucesso. ID: {cliente['id']}")


def atualizar_cliente():
    listar_clientes()

    if not clientes:
        return

    identificador = ler_inteiro("\nInforme o ID do cliente que deseja atualizar: ")
    cliente = buscar_por_id(clientes, identificador)

    if cliente is None:
        print("Cliente não encontrado.")
        return

    print("Deixe o campo vazio para manter o valor atual.")
    novo_nome = input(f"Nome [{cliente['nome']}]: ").strip()
    novo_telefone = input(f"Telefone [{cliente['telefone']}]: ").strip()

    if novo_nome:
        cliente["nome"] = novo_nome

    if novo_telefone:
        cliente["telefone"] = novo_telefone

    salvar_dados()
    print("Dados do cliente atualizados com sucesso.")


def menu_clientes():
    while True:
        titulo("MENU DE CLIENTES")
        print("1 - Cadastrar cliente")
        print("2 - Listar clientes")
        print("3 - Atualizar cliente")
        print("0 - Voltar")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_cliente()
            pausar()
        elif opcao == "2":
            listar_clientes()
            pausar()
        elif opcao == "3":
            atualizar_cliente()
            pausar()
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
            pausar()


# -------------------- Veículos --------------------

def listar_veiculos():
    titulo("VEÍCULOS CADASTRADOS")

    if not veiculos:
        print("Nenhum veículo cadastrado.")
        return

    for veiculo in veiculos:
        cliente = buscar_por_id(clientes, veiculo["id_cliente"])
        nome_cliente = cliente["nome"] if cliente else "Cliente não encontrado"

        print(
            f"ID: {veiculo['id']} | "
            f"Placa: {veiculo['placa']} | "
            f"Modelo: {veiculo['modelo']} | "
            f"Cor: {veiculo['cor']} | "
            f"Motorização: {veiculo['motorizacao']} | "
            f"Proprietário: {nome_cliente}"
        )


def cadastrar_veiculo():
    titulo("CADASTRAR VEÍCULO")

    if not clientes:
        print("Cadastre pelo menos um cliente antes de cadastrar um veículo.")
        return

    listar_clientes()
    id_cliente = ler_inteiro("\nInforme o ID do proprietário: ")
    cliente = buscar_por_id(clientes, id_cliente)

    if cliente is None:
        print("Cliente não encontrado.")
        return

    placa = ler_texto("Placa: ").upper()

    for veiculo in veiculos:
        if veiculo["placa"] == placa:
            print("Já existe um veículo cadastrado com essa placa.")
            return

    modelo = ler_texto("Modelo: ")
    cor = ler_texto("Cor: ")
    motorizacao = ler_texto("Motorização: ")

    veiculo = {
        "id": proximo_id(veiculos),
        "id_cliente": id_cliente,
        "placa": placa,
        "modelo": modelo,
        "cor": cor,
        "motorizacao": motorizacao
    }

    veiculos.append(veiculo)
    salvar_dados()

    print(f"\nVeículo {modelo} cadastrado para {cliente['nome']}.")


def menu_veiculos():
    while True:
        titulo("MENU DE VEÍCULOS")
        print("1 - Cadastrar veículo")
        print("2 - Listar veículos")
        print("0 - Voltar")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_veiculo()
            pausar()
        elif opcao == "2":
            listar_veiculos()
            pausar()
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
            pausar()


# -------------------- Ordens de serviço --------------------

def calcular_total(pecas, mao_obra):
    total_pecas = 0.0

    for peca in pecas:
        total_pecas += peca["quantidade"] * peca["valor_unitario"]

    return total_pecas + mao_obra


def cadastrar_ordem():
    titulo("NOVA ORDEM DE SERVIÇO")

    if not veiculos:
        print("Cadastre um veículo antes de abrir uma ordem de serviço.")
        return

    listar_veiculos()
    id_veiculo = ler_inteiro("\nInforme o ID do veículo: ")
    veiculo = buscar_por_id(veiculos, id_veiculo)

    if veiculo is None:
        print("Veículo não encontrado.")
        return

    problema = ler_texto("Problema relatado pelo cliente: ")
    diagnostico = ler_texto("Diagnóstico: ")
    servico = ler_texto("Serviço a ser realizado: ")

    pecas = []
    adicionar_peca = input("\nDeseja adicionar uma peça? (s/n): ").strip().lower()

    if adicionar_peca == "s":
        descricao = ler_texto("Descrição da peça: ")
        quantidade = ler_inteiro("Quantidade: ")
        valor_unitario = ler_numero("Valor unitário: R$ ")

        pecas.append({
            "descricao": descricao,
            "quantidade": quantidade,
            "valor_unitario": valor_unitario
        })

    mao_obra = ler_numero("Valor da mão de obra: R$ ")
    total = calcular_total(pecas, mao_obra)

    ordem = {
        "id": proximo_id(ordens),
        "id_veiculo": id_veiculo,
        "problema": problema,
        "diagnostico": diagnostico,
        "servico": servico,
        "pecas": pecas,
        "mao_obra": mao_obra,
        "total": total,
        "status": "Aberta",
        "pagamento": "Pendente"
    }

    ordens.append(ordem)
    salvar_dados()

    print(f"\nOrdem de serviço nº {ordem['id']} cadastrada.")
    print(f"Valor total: {formatar_dinheiro(total)}")


def exibir_ordem(ordem):
    veiculo = buscar_por_id(veiculos, ordem["id_veiculo"])
    cliente = buscar_por_id(clientes, veiculo["id_cliente"]) if veiculo else None

    print("\n" + "-" * 55)
    print(f"ORDEM DE SERVIÇO Nº {ordem['id']}")
    print(f"Cliente: {cliente['nome'] if cliente else 'Não encontrado'}")
    print(f"Veículo: {veiculo['modelo'] if veiculo else 'Não encontrado'}")
    print(f"Placa: {veiculo['placa'] if veiculo else 'Não encontrada'}")
    print(f"Problema: {ordem['problema']}")
    print(f"Diagnóstico: {ordem['diagnostico']}")
    print(f"Serviço: {ordem['servico']}")

    if ordem["pecas"]:
        print("Peças:")
        for peca in ordem["pecas"]:
            subtotal = peca["quantidade"] * peca["valor_unitario"]
            print(
                f"  - {peca['descricao']} | "
                f"Qtd.: {peca['quantidade']} | "
                f"Unitário: {formatar_dinheiro(peca['valor_unitario'])} | "
                f"Subtotal: {formatar_dinheiro(subtotal)}"
            )
    else:
        print("Peças: Nenhuma")

    print(f"Mão de obra: {formatar_dinheiro(ordem['mao_obra'])}")
    print(f"Total: {formatar_dinheiro(ordem['total'])}")
    print(f"Status: {ordem['status']}")
    print(f"Pagamento: {ordem['pagamento']}")
    print("-" * 55)


def listar_ordens():
    titulo("ORDENS DE SERVIÇO")

    if not ordens:
        print("Nenhuma ordem de serviço cadastrada.")
        return

    for ordem in ordens:
        veiculo = buscar_por_id(veiculos, ordem["id_veiculo"])
        modelo = veiculo["modelo"] if veiculo else "Veículo não encontrado"

        print(
            f"OS: {ordem['id']} | "
            f"Veículo: {modelo} | "
            f"Status: {ordem['status']} | "
            f"Pagamento: {ordem['pagamento']} | "
            f"Total: {formatar_dinheiro(ordem['total'])}"
        )


def consultar_ordem():
    listar_ordens()

    if not ordens:
        return

    identificador = ler_inteiro("\nInforme o número da OS: ")
    ordem = buscar_por_id(ordens, identificador)

    if ordem is None:
        print("Ordem de serviço não encontrada.")
    else:
        exibir_ordem(ordem)


def atualizar_status():
    listar_ordens()

    if not ordens:
        return

    identificador = ler_inteiro("\nInforme o número da OS: ")
    ordem = buscar_por_id(ordens, identificador)

    if ordem is None:
        print("Ordem de serviço não encontrada.")
        return

    print("\n1 - Aberta")
    print("2 - Em andamento")
    print("3 - Concluída")

    opcao = input("Novo status: ").strip()

    if opcao == "1":
        ordem["status"] = "Aberta"
    elif opcao == "2":
        ordem["status"] = "Em andamento"
    elif opcao == "3":
        ordem["status"] = "Concluída"
    else:
        print("Opção inválida. Status não alterado.")
        return

    salvar_dados()
    print("Status atualizado com sucesso.")


def atualizar_pagamento():
    listar_ordens()

    if not ordens:
        return

    identificador = ler_inteiro("\nInforme o número da OS: ")
    ordem = buscar_por_id(ordens, identificador)

    if ordem is None:
        print("Ordem de serviço não encontrada.")
        return

    print("\n1 - Pendente")
    print("2 - Pago")

    opcao = input("Situação do pagamento: ").strip()

    if opcao == "1":
        ordem["pagamento"] = "Pendente"
    elif opcao == "2":
        ordem["pagamento"] = "Pago"
    else:
        print("Opção inválida. Pagamento não alterado.")
        return

    salvar_dados()
    print("Pagamento atualizado com sucesso.")


def menu_ordens():
    while True:
        titulo("MENU DE ORDENS DE SERVIÇO")
        print("1 - Cadastrar ordem de serviço")
        print("2 - Listar ordens")
        print("3 - Consultar detalhes de uma OS")
        print("4 - Atualizar status do reparo")
        print("5 - Atualizar situação do pagamento")
        print("0 - Voltar")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_ordem()
            pausar()
        elif opcao == "2":
            listar_ordens()
            pausar()
        elif opcao == "3":
            consultar_ordem()
            pausar()
        elif opcao == "4":
            atualizar_status()
            pausar()
        elif opcao == "5":
            atualizar_pagamento()
            pausar()
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
            pausar()


# -------------------- Relatórios --------------------

def gerar_relatorio():
    titulo("RELATÓRIO DA OFICINA")

    abertas = 0
    andamento = 0
    concluidas = 0
    pendentes = 0
    faturamento = 0.0

    for ordem in ordens:
        if ordem["status"] == "Aberta":
            abertas += 1
        elif ordem["status"] == "Em andamento":
            andamento += 1
        elif ordem["status"] == "Concluída":
            concluidas += 1

        if ordem["pagamento"] == "Pendente":
            pendentes += 1
        elif ordem["pagamento"] == "Pago":
            faturamento += ordem["total"]

    print(f"Clientes cadastrados: {len(clientes)}")
    print(f"Veículos cadastrados: {len(veiculos)}")
    print(f"Ordens de serviço: {len(ordens)}")
    print(f"\nOrdens abertas: {abertas}")
    print(f"Ordens em andamento: {andamento}")
    print(f"Ordens concluídas: {concluidas}")
    print(f"Pagamentos pendentes: {pendentes}")
    print(f"\nFaturamento recebido: {formatar_dinheiro(faturamento)}")


# -------------------- Menu principal --------------------

def menu_principal():
    carregar_dados()

    while True:
        titulo("MECHMANAGER")
        print("Sistema de gerenciamento de oficina mecânica")
        print("\n1 - Gerenciar clientes")
        print("2 - Gerenciar veículos")
        print("3 - Ordens de serviço")
        print("4 - Relatórios")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            menu_clientes()
        elif opcao == "2":
            menu_veiculos()
        elif opcao == "3":
            menu_ordens()
        elif opcao == "4":
            gerar_relatorio()
            pausar()
        elif opcao == "0":
            salvar_dados()
            print("\nDados salvos. Até logo!")
            break
        else:
            print("Opção inválida.")
            pausar()


if __name__ == "__main__":
    menu_principal()
