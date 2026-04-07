from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import List, Dict, Optional

app = FastAPI(title="Sistema de Gerenciamento de Acervo - Biblioteca")

# 1. Definição do Modelo de Dados
class Livro(BaseModel):
    titulo: str
    autor: str
    ano: int
    disponivel: bool

# Acervo em memória
acervo: List[Livro] = []

# --- ENDPOINTS SOLICITADOS ---

# 1. Cadastrar livro - POST: /livro
@app.post("/livro")
def cadastrar_livro(livro: Livro) -> Dict[str, str]:
    acervo.append(livro)
    return {"message": f"O livro {livro.titulo} foi adicionado ao acervo"}

# 2. Listar todos os livros - GET /livros
@app.get("/livros", response_model=List[Livro])
def listar_livros() -> List[Livro]:
    return acervo

# 3. Buscar livro por título - GET /livro/{titulo}
@app.get("/livro/titulo")
def buscar_por_titulo(titulo: str):
    # Busca ignorando maiúsculas/minúsculas para melhor usabilidade
    for livro in acervo:
        if livro.titulo.lower() == titulo.lower():
            return livro
    return {"message": "Livro não encontrado"}

# 4. Filtrar livros por disponibilidade - GET /livros/filtrar
@app.get("/livros/filtrar", response_model=List[Livro])
def filtrar_por_disponibilidade(disponivel: bool = Query(...)) -> List[Livro]:
    livros_filtrados = [livro for livro in acervo if livro.disponivel == disponivel]
    return livros_filtrados


