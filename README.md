# Sistema de controle de estoque

Projeto em Python que comecei para praticar. Trabalho com almoxarifado e queria fazer algo parecido com o que vejo no dia a dia: saber quanto tem de cada produto e registrar o que entra e o que sai.

Faz parte dos meus estudos em Python e desenvolvimento de software. Ele começou como um programa de terminal com SQLite e agora estou transformando em uma API com FastAPI, uma etapa de cada vez. A ideia é continuar evoluindo conforme eu aprendo. O README mostra em que ponto estou.

## O que já funciona

**Menu no terminal** (`estoque.py`)

- cadastrar produto (nome, preço e quantidade), sem aceitar nome repetido
- listar produtos e buscar por nome
- adicionar e remover estoque, sem deixar o saldo ficar negativo
- ver o valor total do estoque
- validação dos valores digitados, com mensagem de erro para o usuário

**API** (`app/main.py`)

- CRUD de produtos: `GET`, `POST`, `PUT` e `DELETE`
- validação dos dados com Pydantic
- documentação automática em `/docs`

Por enquanto a API guarda os produtos em uma lista na memória. Quando o servidor reinicia, tudo some. Ela ainda não está ligada ao banco.

## Tecnologias

Python 3, SQLite, FastAPI e Pydantic.

## Como rodar

Precisa de Python 3 (usei o 3.12).

```
git clone https://github.com/hq305/sistema-controle-estoque.git
cd sistema-controle-estoque
python -m venv .venv
```

Ativar a venv no Windows (PowerShell):

```
.venv\Scripts\Activate.ps1
```

No Linux ou Mac:

```
source .venv/bin/activate
```

Instalar as dependências:

```
pip install -r requirements.txt
```

Para usar o menu no terminal:

```
python estoque.py
```

Para subir a API:

```
fastapi dev app/main.py
```

Depois é só abrir http://127.0.0.1:8000/docs e testar as rotas por lá.

O banco SQLite (`dados/estoque.db`) é criado sozinho na primeira vez que o menu roda. Essa pasta não vai para o repositório.

## Como o código está organizado

```
estoque.py     menu do terminal, só pergunta e mostra
servico.py     regras do estoque e acesso ao banco
app/main.py    rotas da API
dados/         banco SQLite, criado ao rodar
```

Separei o `servico.py` do menu para que a lógica não dependa de `input` e `print`. Assim a mesma lógica pode ser usada pelo terminal e, mais para frente, pela API.

## O que pratiquei até aqui

- separar a lógica da interface, em vez de misturar `input`, `print` e SQL na mesma função
- SQLite com consultas parametrizadas e conexão sempre fechada com `try/finally`
- validação de dados e tratamento de erros com `raise` e `try/except`
- rotas e métodos HTTP com FastAPI, e validação de entrada com Pydantic
- Git e GitHub, com um commit para cada etapa

## O que falta

- [x] menu no terminal com SQLite
- [x] separar a lógica da interface
- [x] API com CRUD de produtos em memória
- [ ] ligar a API ao `servico.py` e ao banco, com `id` de verdade em cada produto
- [ ] editar e excluir produtos também no menu
- [ ] histórico de entradas e saídas e relatórios de estoque
- [ ] login e níveis de permissão
- [ ] testes automatizados
- [ ] Docker e PostgreSQL
- [ ] deploy

## Autor

Henry Quintino. Projeto feito para estudo e prática em Python.
