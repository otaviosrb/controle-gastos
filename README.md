# 💰 Controle de Gastos

Projeto evolutivo em Python para registrar gastos e ver totais por categoria.
Feito para praticar o que estou aprendendo no curso de Python e virar um item
do meu portfólio para estágio. 🚀

Repositório: https://github.com/otaviosrb/controle-gastos

## ✨ O que o projeto faz

- 📝 Registrar gastos com descrição, valor e categoria
- 💵 Ver o total gasto
- 🏷️ Ver o total de uma categoria
- 📊 Ver um resumo com todos os gastos e o total de cada categoria
- 🗑️ Apagar um gasto por número
- 💾 Salvar os gastos em JSON, então nada se perde ao fechar o programa
- 🛡️ Tratar erro de digitação e valores inválidos sem quebrar o programa

## ▶️ Como rodar

Criar e ativar o ambiente virtual (na pasta do projeto):

```bash
python -m venv .venv
.\.venv\Scripts\activate
```

Depois, rodar o programa:

```bash
python main.py
```

Para sair do ambiente virtual:

```bash
deactivate
```

O projeto só usa a biblioteca padrão do Python (`os`, `json`, `functools`),
então o `requirements.txt` está vazio por enquanto. O `.venv/` é ignorado
pelo Git através do `.gitignore`.

## 🧭 Menu

```
===== CONTROLE DE GASTOS =====
[1] Registrar gasto
[2] Ver total
[3] Ver por categoria
[4] Ver resumo
[5] Apagar gasto
[6] Sair
```

## ⚙️ Como funciona

- 🧱 **Classe `Gasto` (OOP):** cada gasto agora é um objeto da classe `Gasto`
  em vez de um dicionário solto.
  - `@property` e `@valor.setter`: garantem que `valor` seja sempre maior que
    zero tanto na criação quanto em alterações futuras, levantando `ValueError`
    caso contrário.
  - `para_dicionario()`: converte o objeto para `dict` na hora de serializar
    em JSON.
  - `__str__()`: formata a exibição do gasto (ex: `Café - alimentação - R$ 8.50`)
    para limpar os `print` do resumo e do menu de remoção.
- 🔒 **Closure:** `criar_controle()` guarda a lista `gastos` (agora com objetos
  `Gasto`) e o `total`, e devolve as funções que usam esse estado. O `total` é
  atualizado com `nonlocal` e recalculado ao abrir o programa a partir dos gastos
  salvos.
- 🗂️ **Tabela de despacho:** o menu usa um dicionário que liga cada opção à
  função correspondente, em vez de uma cadeia de `if/elif`. A opção de sair
  fica fora do dicionário.
- 💾 **Persistência em JSON:** `salvar()` converte os objetos `Gasto` usando
  `para_dicionario()` antes do `json.dump()`, e `ler()` reconstrói objetos
  `Gasto` a partir do JSON carregado. Se o arquivo não existe, `ler()` devolve
  uma lista vazia.
- 🔍 **Resumo com `filter` e `reduce`:** para cada categoria,
  `ver_categorias()` lista as categorias únicas, `filter` separa só os
  gastos daquela categoria e `reduce` soma os valores deles (`gasto.valor`),
  começando do 0.
- 🛡️ **Tratamento de erros:** `registrar_menu` e `apagar_gasto_menu` usam
  `try/except ValueError` na conversão dos inputs, e `registrar()` captura o
  `ValueError` levantado pela validação da classe `Gasto`.
- 🗑️ **Apagar gasto:** `apagar_gasto()` valida o número, desconta
  `gasto.valor` do `total`, remove o gasto com `pop()` e salva o arquivo
  novamente.

## 🧪 Teste

Registrar: mercado 120, transporte 30, mercado 80.

Resultado esperado: total **R$ 230,00**, mercado **R$ 200,00**,
transporte **R$ 30,00**.

Depois, apagar o gasto número 2 (transporte): total **R$ 200,00**,
só mercado na lista.

## 📈 Evolução

- esqueleto com closure, `registrar`, `ver_total`, `ver_por_categoria` e
  `ver_resumo`.
- menu com `while True` e `input`.
- menu refatorado para tabela de despacho e função `ver_categorias()` extraída
  e reaproveitada no resumo.
- persistência em JSON com `salvar()` e `ler()`.
- opção de apagar gasto por número.
- tratamento de erro de digitação com `try/except`.
- resumo refeito com `filter` e `reduce`.
- `registrar` limpo com guard clause.
- venv do projeto com `requirements.txt` e `.gitignore`.
- refatoração para a classe `Gasto` com `@property`/`@valor.setter`, `__str__`
  e `para_dicionario()`.

Um commit por etapa, para mostrar a evolução.

## 🔜 Próximos passos

- 🏗️ Desacoplar a persistência com `RepositorioBase` e `RepositorioJSON`
  (classes abstratas com `abc`)
- 🗄️ Banco de dados (SQLite e depois MySQL)
- ✅ Testes automatizados

## 🛠️ Tecnologias

Python 3, sem bibliotecas externas. 🐍
