# GETBM2-REFACTOR-CRITICAL
# Status: Pendente
# Escopo: Modelo administrativo legado.
# Motivo: estrutura persistente anterior não representa integralmente
# o domínio vigente do GetBM 2.0.
#
# Revisar:
# - Projeto como raiz e fronteira de isolamento;
# - Acesso ao Projeto como relação Usuario + Projeto + papel;
# - substituição dos conceitos Backlog/Seguimento quando aplicável;
# - novas entidades e relacionamentos definidos pelo domínio 2.0;
# - integridade, autoria e histórico.
#
# Fonte: Mapa de Dominio GetBM 2.0 v1.1.
# Acao atual: preservar como referencia; nao refatorar ainda.

from app import db

class Backlog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(255), nullable=False)
    projeto_id = db.Column(db.Integer, db.ForeignKey('projeto.id', ondelete='CASCADE'), nullable=False)