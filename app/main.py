from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import servico  

app = FastAPI(
    title="Sistema de Gestão de Estoque",
    description="controle de estoque",
    version="1.0.0"
)
servico.criar_tabela()
    

class Produto(BaseModel):
    nome: str
    preco: float
    quantidade: int


@app.get("/produtos")
def listar_produtos():
    resultado = []
    linhas = servico.listar_produtos()
    for nome, preco, quantidade, produto_id in linhas:
        resultado.append({"id": produto_id, "nome": nome, "preco": preco, "quantidade": quantidade})
    return resultado


@app.post("/produtos", status_code=201)
def criar_produto(produto: Produto):
    try:
        novo_id = servico.cadastrar_produto(produto.nome, produto.preco, produto.quantidade)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"id": novo_id, "nome": produto.nome, "preco": produto.preco, "quantidade": produto.quantidade}


@app.get("/produtos/{produto_id}")
def buscar_produto(produto_id: int):
    linha = servico.buscar_produto_por_id(produto_id)
    if linha is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    nome, preco, quantidade, _ = linha
    return {"id": produto_id, "nome": nome, "preco": preco, "quantidade": quantidade}


@app.put("/produtos/{produto_id}")
def atualizar_produto(produto_id: int, produto: Produto):
    try:
        servico.atualizar_produto(produto_id, produto.nome, produto.preco, produto.quantidade)
    except servico.ProdutoNaoEncontrado as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"id": produto_id, "nome": produto.nome, "preco": produto.preco, "quantidade": produto.quantidade}
    

    
@app.delete("/produtos/{produto_id}")
def deletar_produto(produto_id: int):
    try:
        servico.deletar_produto(produto_id)
    except servico.ProdutoNaoEncontrado as e:
        raise HTTPException(status_code=404, detail=str(e))
    return {"mensagem": "Produto removido."}

@app.get("/")
def inicio():
    return {
        "mensagem": "Sistema de Estoque funcionando!"
    }