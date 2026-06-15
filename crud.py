from sqlalchemy.orm import Session
import models, schemas

# ===== ATLETA =====
def criar_atleta(db: Session, atleta: schemas.AtletaCreate):
    db_atleta = models.Atleta(**atleta.model_dump())
    db.add(db_atleta)
    db.commit()
    db.refresh(db_atleta)
    return db_atleta

def listar_atletas(db: Session):
    return db.query(models.Atleta).all()

def buscar_atleta(db: Session, atleta_id: int):
    return db.query(models.Atleta).filter(models.Atleta.id == atleta_id).first()

def buscar_atleta_por_email(db: Session, email: str):
    return db.query(models.Atleta).filter(models.Atleta.email == email).first()

def atualizar_atleta(db: Session, atleta_id: int, dados: schemas.AtletaCreate):
    atleta = db.query(models.Atleta).filter(models.Atleta.id == atleta_id).first()
    if not atleta:
        return None
    atleta.nome = dados.nome
    atleta.email = dados.email
    atleta.faixa = dados.faixa
    atleta.academia = dados.academia
    db.commit()
    db.refresh(atleta)
    return atleta

# ===== CAMPEONATO =====
def criar_campeonato(db: Session, c: schemas.CampeonatoCreate):
    db_c = models.Campeonato(**c.model_dump())
    db.add(db_c)
    db.commit()
    db.refresh(db_c)
    return db_c

def listar_campeonatos(db: Session):
    return db.query(models.Campeonato).all()

def buscar_campeonato(db: Session, id: int):
    return db.query(models.Campeonato).filter(models.Campeonato.id == id).first()

# ===== INSCRICAO =====
def criar_inscricao(db: Session, i: schemas.InscricaoCreate):
    db_i = models.Inscricao(**i.model_dump())
    db.add(db_i)
    db.commit()
    db.refresh(db_i)
    return db_i

def listar_inscricoes_atleta(db: Session, atleta_id: int):
    return db.query(models.Inscricao).filter(
        models.Inscricao.atleta_id == atleta_id
    ).all()

# ===== UPDATE e DELETE de INSCRICAO =====
def buscar_inscricao(db: Session, inscricao_id: int):
    return db.query(models.Inscricao).filter(models.Inscricao.id == inscricao_id).first()

def atualizar_inscricao(db: Session, inscricao_id: int, dados: schemas.InscricaoCreate):
    insc = db.query(models.Inscricao).filter(models.Inscricao.id == inscricao_id).first()
    if not insc:
        return None
    insc.categoria = dados.categoria
    insc.peso = dados.peso
    insc.atleta_id = dados.atleta_id
    insc.campeonato_id = dados.campeonato_id
    db.commit()
    db.refresh(insc)
    return insc

def deletar_inscricao(db: Session, inscricao_id: int):
    insc = db.query(models.Inscricao).filter(models.Inscricao.id == inscricao_id).first()
    if not insc:
        return None
    db.delete(insc)
    db.commit()
    return insc