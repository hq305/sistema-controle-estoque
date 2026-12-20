import os
import sqlite3

pasta_dados = 'dados'
banco = os.path.join(pasta_dados, 'estoque.db')


def conexao():
    os.makedirs(pasta_dados, exist_ok=True)  # cria a pasta se ela não existir
    conn = sqlite3.connect(banco)
    cursor = conn.cursor()
    return conn, cursor


def criar_tabela():
    conn, cursor = conexao()
    cursor.execute('''CREATE TABLE IF NOT EXISTS produtos(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        preco REAL,
        quantidade INTEGER)''')
    conn.commit()
    conn.close()


def cadastrar_produto(produto, preco, quantidade):
    produto = produto.strip()
    if not produto:
        raise ValueError('O produto nao pode ser vazio.')

    if preco <= 0:
        raise ValueError('O preço deve ser maior que zero!')

    if quantidade < 0:
        raise ValueError('A quantidade não pode ser negativa.')

    conn, cursor = conexao()
    try:
        cursor.execute('SELECT nome FROM produtos WHERE LOWER(nome) = LOWER(?)', (produto,))
        if cursor.fetchone():
            raise ValueError('Produto ja cadastrado')
        cursor.execute('INSERT INTO produtos (nome, preco, quantidade) VALUES (?, ?, ?)',(produto, preco, quantidade))
        novo_id = cursor.lastrowid
        conn.commit()
        return novo_id      
    finally:
        conn.close()


def listar_produtos():
    conn, cursor = conexao()
    try:
        cursor.execute("SELECT nome, preco, quantidade, id FROM produtos")
        produtos_do_banco = cursor.fetchall()
        return produtos_do_banco
    finally:
        conn.close()


def buscar_produto(nome):
    nome = nome.strip()
    conn, cursor = conexao()
    try:
        cursor.execute('SELECT nome, preco, quantidade, id FROM produtos WHERE LOWER(nome) = LOWER(?)', (nome,))
        return cursor.fetchone()
    finally:
        conn.close()


def adicionar_estoque(nome, quantidade):
    nome = nome.strip()
    if quantidade <= 0:
        raise ValueError('A quantidade deve ser maior que zero!')
    conn, cursor = conexao()
    try:
        cursor.execute('UPDATE produtos SET quantidade = quantidade + ? WHERE LOWER(nome) = LOWER(?)', (quantidade, nome))
        if cursor.rowcount == 0:
            raise ValueError('produto nao encontrado!')
        conn.commit()
        cursor.execute('SELECT nome, preco, quantidade FROM produtos WHERE LOWER(nome) = LOWER(?)', (nome,))
        return cursor.fetchone()
    finally:
        conn.close()
        

def remover_estoque(nome, quantidade):
    nome = nome.strip()
    if quantidade <= 0:
        raise ValueError('A quantidade deve ser maior que zero!')
    conn, cursor = conexao()
    try:
        cursor.execute('SELECT quantidade FROM produtos WHERE LOWER(nome) = LOWER(?)',(nome,))
        estoque = cursor.fetchone()
        if estoque is None:
            raise ValueError('produto nao encontrado!')
        saldo = estoque[0]
        
        if saldo < quantidade:
            raise ValueError('Estoque insuficiente!')
        cursor.execute('UPDATE produtos SET quantidade = quantidade - ? WHERE LOWER(nome) = LOWER(?)', (quantidade, nome))
        conn.commit()
        cursor.execute('SELECT nome, preco, quantidade FROM produtos WHERE LOWER(nome) = LOWER(?)', (nome,))
        return cursor.fetchone()
        
    finally:
        conn.close()    


def valor_total():
    conn, cursor = conexao()
    try:
        cursor.execute("SELECT SUM(preco * quantidade) FROM produtos")
        resultado = cursor.fetchone()
        estoque_total = resultado[0] if resultado[0] is not None else 0
        return estoque_total
    finally:
        conn.close()
