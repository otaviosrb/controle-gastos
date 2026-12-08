import os, json
from functools import reduce

MOEDA = 'R$'
CAMINHO_ARQUIVO = 'gastos.json'
def salvar(gastos, caminho_arquivo):
    with open(caminho_arquivo, 'w', encoding='utf8') as arquivo:
        json.dump(gastos, arquivo, indent=2)

def ler(caminho_arquivo):
    try:
        with open(caminho_arquivo, 'r', encoding='utf8') as arquivo:
            dados = json.load(arquivo)
            return dados
    except FileNotFoundError:
        return []

def criar_controle():
    gastos = ler(CAMINHO_ARQUIVO)
    total = sum(gasto['valor'] for gasto in gastos)

    def registrar(descricao, valor, categoria="outros"):
        os.system('cls')
        nonlocal total

        if valor <= 0:
            print('Valor inválido!')
            return
        total += valor
        gastos.append({"descricao": descricao, "valor": valor, "categoria": categoria})
        salvar(gastos, CAMINHO_ARQUIVO)
        print(f'{descricao} registrado: {MOEDA} {valor:.2f}')

    def ver_total():
        os.system('cls')
        print(f'Total gasto: {MOEDA} {total:.2f}')

    def ver_categorias():
        categorias = []
        for gasto in gastos:
            if gasto['categoria'] not in categorias:
                categorias.append(gasto['categoria'])
        return categorias

    def ver_por_categoria(categoria):
        os.system('cls')
        total_categoria = 0
        
        for gasto in gastos:
            if gasto['categoria'] == categoria:
                total_categoria += gasto['valor']

        print(f'Total em {categoria}: {MOEDA} {total_categoria:.2f}')

    def ver_resumo():
        os.system('cls')
        print(f'Total gasto: {MOEDA} {total:.2f}\n')
        print('Gastos:')
        for i, gasto in enumerate(gastos, start=1):
            print(f'{i}. {gasto["descricao"]} - {gasto["categoria"]} - {MOEDA} {gasto["valor"]:.2f}')
        print('\nPor categoria: ')
        categorias = ver_categorias()

        for categoria in categorias:
            gastos_categoria = filter(lambda gasto: gasto['categoria'] == categoria, gastos)
            total_categoria = reduce(lambda total, gasto: total + gasto['valor'], gastos_categoria, 0)
            print(f'{categoria}: {MOEDA} {total_categoria:.2f}')
        print()

    def ver_menu_entrada():
        print('===== CONTROLE DE GASTOS =====')
        print('[1] Registrar gasto')
        print('[2] Ver total')
        print('[3] Ver por categoria')
        print('[4] Ver resumo')
        print('[5] Apagar gasto')
        print('[6] Sair')
        opcao = input('Escolha uma opção: ')
        return opcao
    
    def registrar_menu():
        descricao = input('Descrição: ')
        try:
            valor = float(input('Valor: '))
            if valor <= 0:
                os.system('cls')
                print('Valor inválido!')
                return
        except ValueError:
            os.system('cls')
            print('Valor inválido!')
            return
        categoria = input('Categoria: ') or 'outros'
        registrar(descricao, valor, categoria)
    
    def ver_por_categoria_menu():
        categorias = ver_categorias()
        if not categorias:
            os.system('cls')
            print('Nenhuma categoria registrada!')
            return
        print('Categorias disponíveis: ')
        print(*categorias, sep='\n')
        categoria = input('Categoria: ')
        ver_por_categoria(categoria)

    def apagar_gasto(num_gasto):
        nonlocal total
        if num_gasto < 1 or num_gasto > len(gastos):
            os.system('cls')
            print('Número inválido!')
            return
        total -= gastos[num_gasto - 1]['valor']
        gastos.pop(num_gasto - 1)
        salvar(gastos, CAMINHO_ARQUIVO)

    def apagar_gasto_menu():
        if not gastos:
            print('Sem gastos registrados!')
            return
        os.system('cls')
        print('Gastos:')
        for i, gasto in enumerate(gastos, start=1):
            print(f'{i}. {gasto['descricao']} - {gasto['categoria']} - {MOEDA}{gasto['valor']:.2f}')
        try:
            num_gasto = int(input('Digite o número do gasto que deseja apagar: '))
            apagar_gasto(num_gasto)
        except ValueError:
            os.system('cls')
            print('Número inválido!')
            return

    return registrar, ver_total, ver_por_categoria, ver_resumo, ver_menu_entrada, registrar_menu, ver_por_categoria_menu, ver_categorias, apagar_gasto, apagar_gasto_menu

registrar, ver_total, ver_por_categoria, ver_resumo, ver_menu_entrada, registrar_menu, ver_por_categoria_menu, ver_categorias, apagar_gasto, apagar_gasto_menu = criar_controle()

while True:
    opcao = ver_menu_entrada()
    if opcao == '6':
        break
    comandos = {
        '1': registrar_menu,
        '2': ver_total,
        '3': ver_por_categoria_menu,
        '4': ver_resumo,
        '5': apagar_gasto_menu,
    }

    comando = comandos.get(opcao)
    if comando is None:
        os.system('cls')
        print('Opção inválida!')
    else:
        comando()
