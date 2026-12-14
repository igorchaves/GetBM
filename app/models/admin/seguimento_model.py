# GETBM2-REFACTOR-CRITICAL
# Status: Pendente
# Escopo: Conceito legado de Seguimento.
# Motivo: a entidade Seguimento nao faz parte do dominio vigente do GetBM 2.0.
#
# Direcao 2.0:
# - revisar a finalidade original deste model;
# - confrontar o conceito com a estrutura Projeto > Ramos > Funcionalidades;
# - avaliar se existe regra ou informacao reutilizavel;
# - nao assumir equivalencia entre Seguimento e Ramo sem validacao.
#
# Fonte: Mapa de Dominio GetBM 2.0 v1.1.
# Acao atual: preservar como referencia; nao refatorar ainda.

from app import db

class Seguimento(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(255), nullable=False)
    projeto_id = db.Column(db.Integer, db.ForeignKey('projeto.id', ondelete='CASCADE'), nullable=False)

