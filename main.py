from fastapi import FastAPI, Depends, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from typing import List

import models, schemas, crud
from database import engine, get_db

# Cria as tabelas no banco
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GI App API",
    description="API de inscrições para campeonatos de Jiu-Jitsu",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/painel", include_in_schema=False)
def painel():
    return FileResponse("static/index.html")

# ===== ATLETAS =====
@app.post("/atletas", response_model=schemas.AtletaOut, tags=["Atletas"])
def criar_atleta(atleta: schemas.AtletaCreate, db: Session = Depends(get_db)):
    existente = crud.buscar_atleta_por_email(db, atleta.email)
    if existente:
        raise HTTPException(status_code=400, detail="E-mail já cadastrado")
    return crud.criar_atleta(db, atleta)

@app.get("/atletas", response_model=List[schemas.AtletaOut], tags=["Atletas"])
def listar_atletas(db: Session = Depends(get_db)):
    return crud.listar_atletas(db)

@app.get("/atletas/emails", response_model=List[str], tags=["Atletas"])
def listar_emails(db: Session = Depends(get_db)):
    atletas = crud.listar_atletas(db)
    return [a.email for a in atletas]

@app.get("/atletas/{atleta_id}", response_model=schemas.AtletaOut, tags=["Atletas"])
def buscar_atleta(atleta_id: int, db: Session = Depends(get_db)):
    a = crud.buscar_atleta(db, atleta_id)
    if not a:
        raise HTTPException(404, "Atleta não encontrado")
    return a

@app.put("/atletas/{atleta_id}", response_model=schemas.AtletaOut, tags=["Atletas"])
def atualizar_atleta(atleta_id: int, dados: schemas.AtletaCreate, db: Session = Depends(get_db)):
    existente = crud.buscar_atleta_por_email(db, dados.email)
    if existente and existente.id != atleta_id:
        raise HTTPException(status_code=400, detail="E-mail já cadastrado por outro atleta")
    atleta = crud.atualizar_atleta(db, atleta_id, dados)
    if not atleta:
        raise HTTPException(404, "Atleta não encontrado")
    return atleta

# ===== CAMPEONATOS =====
@app.post("/campeonatos", response_model=schemas.CampeonatoOut, tags=["Campeonatos"])
def criar_campeonato(c: schemas.CampeonatoCreate, db: Session = Depends(get_db)):
    return crud.criar_campeonato(db, c)

@app.get("/campeonatos", response_model=List[schemas.CampeonatoOut], tags=["Campeonatos"])
def listar_campeonatos(db: Session = Depends(get_db)):
    return crud.listar_campeonatos(db)

@app.get("/campeonatos/{id}", response_model=schemas.CampeonatoOut, tags=["Campeonatos"])
def buscar_campeonato(id: int, db: Session = Depends(get_db)):
    c = crud.buscar_campeonato(db, id)
    if not c:
        raise HTTPException(404, "Campeonato não encontrado")
    return c

# ===== INSCRICOES =====
@app.post("/inscricoes", response_model=schemas.InscricaoOut, tags=["Inscricoes"])
def criar_inscricao(i: schemas.InscricaoCreate, db: Session = Depends(get_db)):
    return crud.criar_inscricao(db, i)

@app.get("/inscricoes/atleta/{atleta_id}", response_model=List[schemas.InscricaoOut], tags=["Inscricoes"])
def listar_inscricoes_do_atleta(atleta_id: int, db: Session = Depends(get_db)):
    return crud.listar_inscricoes_atleta(db, atleta_id)

@app.get("/inscricoes/{inscricao_id}", response_model=schemas.InscricaoOut, tags=["Inscricoes"])
def buscar_inscricao(inscricao_id: int, db: Session = Depends(get_db)):
    insc = crud.buscar_inscricao(db, inscricao_id)
    if not insc:
        raise HTTPException(404, "Inscrição não encontrada")
    return insc

@app.put("/inscricoes/{inscricao_id}", response_model=schemas.InscricaoOut, tags=["Inscricoes"])
def atualizar_inscricao(inscricao_id: int, dados: schemas.InscricaoCreate, db: Session = Depends(get_db)):
    insc = crud.atualizar_inscricao(db, inscricao_id, dados)
    if not insc:
        raise HTTPException(404, "Inscrição não encontrada")
    return insc

@app.delete("/inscricoes/{inscricao_id}", tags=["Inscricoes"])
def deletar_inscricao(inscricao_id: int, db: Session = Depends(get_db)):
    insc = crud.deletar_inscricao(db, inscricao_id)
    if not insc:
        raise HTTPException(404, "Inscrição não encontrada")
    return {"mensagem": "Inscrição removida com sucesso"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)