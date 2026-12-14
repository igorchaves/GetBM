# GETBM2-REFACTOR
# Status: Pendente
# Escopo: Modelo Projeto.
# Motivo: Projeto permanece como entidade-raiz do GetBM 2.0,
# mas o modelo legado nao representa integralmente oS dominio vigente.
#
# Direcao 2.0:
# - revisar atributos e relacionamentos;
# - garantir Projeto como fronteira de isolamento;
# - revisar vinculos com acesso, Ramos, Categorias, Sprints e Historico;
# - nao preservar campos legados sem necessidade funcional confirmada.
#S
# Fonte: Mapa de Dominio GetBM 2.0 v1.1.
# Acao atual: preservar conceito; nao refatorar ainda.

from app import db

class Projeto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    codigo_projeto = db.Column(db.String(20), unique=True, nullable=False)
    nome_projeto = db.Column(db.String(100), nullable=False)
    vertical = db.Column(db.String(50), nullable=False)

    backlogs = db.relationship('Backlog', backref='projeto', cascade="all, delete-orphan")
    seguimentos = db.relationship('Seguimento', backref='projeto', cascade="all, delete-orphan")
