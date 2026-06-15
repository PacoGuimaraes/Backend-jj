from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Atleta(Base):
    __tablename__ = "atletas"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    data_nascimento = Column(Date)
    faixa = Column(String)
    academia = Column(String)

    inscricoes = relationship("Inscricao", back_populates="atleta")


class Campeonato(Base):
    __tablename__ = "campeonatos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    data = Column(Date)
    local = Column(String)
    taxa = Column(Float)
    descricao = Column(String)

    inscricoes = relationship("Inscricao", back_populates="campeonato")


class Inscricao(Base):
    __tablename__ = "inscricoes"

    id = Column(Integer, primary_key=True, index=True)
    atleta_id = Column(Integer, ForeignKey("atletas.id"))
    campeonato_id = Column(Integer, ForeignKey("campeonatos.id"))
    categoria = Column(String)
    peso = Column(Float)
    data_inscricao = Column(DateTime, default=datetime.utcnow)

    atleta = relationship("Atleta", back_populates="inscricoes")
    campeonato = relationship("Campeonato", back_populates="inscricoes")