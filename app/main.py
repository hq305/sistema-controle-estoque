from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Sistema de Gestão de Estoque",
    description="controle de estoque",
    version="1.0.0"
)
produtos = []

def verificar_id(produto_id: int):
    if produto_id < 0 or produto_id >= len(produtos):
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    

class Produto(BaseModel):
    nome: str
    preco: float
    quantidade: int


@app.get("/produtos")
def listar_produtos():
    return produtos


@app.post("/produtos")
def criar_produto(produto: Produto):
    produtos.append(produto)
    return produto


@app.get("/produtos/{produto_id}")
def buscar_produto(produto_id: int):
    verificar_id(produto_id)
    return produtos[produto_id]


@app.put("/produtos/{produto_id}")
def atualizar_produto(produto_id: int, produto: Produto):
    verificar_id(produto_id)
    produtos[produto_id] = produto
    return produto

    
@app.delete("/produtos/{produto_id}")
def deletar_produto(produto_id: int):
    verificar_id(produto_id)
    produto_deletado = produtos.pop(produto_id)
    return produto_deletado


@app.get("/")
def inicio():
    return {
        "mensagem": "Sistema de Estoque funcionando!"
    }