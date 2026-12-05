MOEDA = 'R$'
def criar_controle():
    gastos = []
    total = 0

    def registrar(descricao, valor, categoria="outros"):
        nonlocal total

        if valor > 0:
            total += valor
            gastos.append({"descricao": descricao, "valor": valor, "categoria": categoria})
            print(f'{descricao} registrado: {MOEDA} {valor:.2f}')
        else:
            print('Digite um valor válido!')

    def ver_total():
        print(f'Total gasto: {MOEDA} {total:.2f}')

    def ver_por_categoria(categoria):
        total_categoria = 0
        
        for gasto in gastos:
            if gasto['categoria'] == categoria:
                total_categoria += gasto['valor']

        print(f'Total em {categoria}: {MOEDA} {total_categoria:.2f}')

    def ver_resumo():
        print(f'Total gasto: {MOEDA} {total:.2f}')
        print('Gastos:')
        for i, gasto in enumerate(gastos, start=1):
            print(f'{i}. {gasto["descricao"]} - {gasto["categoria"]} - {MOEDA} {gasto["valor"]:.2f}')
        print('Por categoria: ')
        categorias = []
        for gasto in gastos:
            if gasto['categoria'] not in categorias:
                categorias.append(gasto["categoria"])
        
        for categoria in categorias:
            total_categoria = 0
            for gasto in gastos:
                if gasto['categoria'] == categoria:
                    total_categoria += gasto['valor']
            print(f'{categoria}: {MOEDA} {total_categoria:.2f}')


    return registrar, ver_total, ver_por_categoria, ver_resumo

registrar, ver_total, ver_por_categoria, ver_resumo = criar_controle()
while True:
    print('===== CONTROLE DE GASTOS =====')
    print('[1] Registrar gasto')
    print('[2] Ver total')
    print('[3] Ver por categoria')
    print('[4] Ver resumo')
    print('[5] Sair')

    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        descricao = input('Descrição: ')
        valor = float(input('Valor: '))
        categoria = input('Categoria: ')
        registrar(descricao, valor, categoria)

    elif opcao == '2':
        ver_total()

    elif opcao == '3':
        categoria = input('Categoria: ')
        ver_por_categoria(categoria)

    elif opcao == '4':
        ver_resumo()

    elif opcao == '5':
        break

    else:
        print('Opção inválida!')
