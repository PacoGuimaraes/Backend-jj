from pydantic import BaseModel
from datetime import date, datetime
from typing import Optional

# ===== ATLETA =====
class AtletaBase(BaseModel):
    nome: str
    email: str
    data_nascimento: Optional[date] = None
    faixa: Optional[str] = None
    academia: Optional[str] = None

class AtletaCreate(AtletaBase):
    pass

class AtletaOut(AtletaBase):
    id: int
    class Config:
        from_attributes = True

# ===== CAMPEONATO =====
class CampeonatoBase(BaseModel):
    nome: str
    data: Optional[date] = None
    local: Optional[str] = None
    taxa: Optional[float] = 0.0
    descricao: Optional[str] = None

class CampeonatoCreate(CampeonatoBase):
    pass

class CampeonatoOut(CampeonatoBase):
    id: int
    class Config:
        from_attributes = True

# ===== INSCRICAO =====
class InscricaoBase(BaseModel):
    atleta_id: int
    campeonato_id: int
    categoria: str
    peso: float

class InscricaoCreate(InscricaoBase):
    pass

class InscricaoOut(InscricaoBase):
    id: int
    data_inscricao: datetime
    class Config:
        from_attributes = True