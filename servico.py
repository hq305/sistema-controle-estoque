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
    cursor.execute('CREATE TABLE IF NOT EXISTS produtos(nome TEXT, preco REAL, quantidade INTEGER)')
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
            raise ValueError('Produto ja cadrastrado')
        else:
            cursor.execute('INSERT INTO produtos (nome, preco, quantidade) VALUES (?, ?, ?)',
                       (produto, preco, quantidade))
            conn.commit()      
    finally:
        conn.close()


def listar_produtos():
    conn, cursor = conexao()
    try:
        cursor.execute("SELECT nome, preco, quantidade FROM produtos")
        produtos_do_banco = cursor.fetchall()
        return produtos_do_banco
    finally:
        conn.close()


def buscar_produto():
