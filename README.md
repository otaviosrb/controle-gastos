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
- 🛡️ Tratar erro de digitação sem quebrar o programa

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

- 🔒 **Closure:** `criar_controle()` guarda a lista `gastos` e o `total`, e
  devolve as funções que usam esse estado. O `total` é atualizado com
  `nonlocal` e recalculado ao abrir o programa a partir dos gastos salvos.
- 🗂️ **Tabela de despacho:** o menu usa um dicionário que liga cada opção à
  função correspondente, em vez de uma cadeia de `if/elif`. A opção de sair
  fica fora do dicionário.
- 💾 **Persistência em JSON:** `salvar()` e `ler()` ficam fora de
  `criar_controle()`. Os gastos são salvos em `gastos.json` a cada registro
  e a cada remoção, e carregados na abertura. Se o arquivo não existe,
  `ler()` devolve uma lista vazia.
- 🔍 **Resumo com `filter` e `reduce`:** para cada categoria,
  `ver_categorias()` lista as categorias únicas, `filter` separa só os
  gastos daquela categoria e `reduce` soma os valores deles, começando do 0.
- 🛡️ **Tratamento de erros:** `registrar_menu` e `apagar_gasto_menu` usam
  `try/except ValueError` na conversão dos inputs. Se o usuário digitar
  uma letra no valor ou no número, o programa avisa e volta ao menu sem
  quebrar.
- 🚪 **Guard clause:** `registrar()` barra valor menor ou igual a zero logo
  no início, com `return`, sem precisar de `else`. O menu também valida o
  valor antes de pedir a categoria.
- 🗑️ **Apagar gasto:** `apagar_gasto()` valida o número, desconta o valor do
  `total`, remove o gasto com `pop()` e salva o arquivo novamente.

## 🧪 Teste

Registrar: mercado 120, transporte 30, mercado 80.

Resultado esperado: total **R$ 230,00**, mercado **R$ 200,00**,
transporte **R$ 30,00**.

Depois, apagar o gasto número 2 (transporte): total **R$ 200,00**,
só mercado na lista.

## 📈 Evolução

- esqueleto com closure, `registrar`,
  `ver_total`, `ver_por_categoria` e `ver_resumo`.
-  menu com `while True` e `input`.
-  menu refatorado para tabela de despacho e função
  `ver_categorias()` extraída e reaproveitada no resumo.
-  persistência em JSON com `salvar()` e `ler()`.
-  opção de apagar gasto por número.
-  tratamento de erro de digitação com `try/except`.
-  resumo refeito com `filter` e `reduce`.
-  `registrar` limpo com guard clause.
-  venv do projeto com `requirements.txt` e `.gitignore`.

Um commit por etapa, para mostrar a evolução.

## 🔜 Próximos passos

- 🏗️ Refatorar para classes com OOP
- 🗄️ Banco de dados (SQLite e depois MySQL)
- ✅ Testes automatizados

## 🛠️ Tecnologias

Python 3, sem bibliotecas externas. 🐍
