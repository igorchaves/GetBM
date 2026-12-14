# GETBM2-REFACTOR-CRITICAL
# Status: Pendente
# Escopo: Modelo Status global.
# Motivo: Status permanece global no GetBM 2.0, mas o model legado
# nao representa as propriedades funcionais vigentes.
#
# Direcao 2.0:
# - preservar Status como catalogo global;
# - revisar identificacao, ordem e ativacao;
# - suportar propriedades funcionais do ciclo da US;
# - considerar Exige Sprint, Permite mover Funcionalidade e Implantada;
# - manter Status independente de Sprint;
# - nao implementar transicoes ainda nao aprovadas.
#
# Pendencias relacionadas: L01 e L10.
# Acao atual: preservar conceito; reconstruir model posteriormente.

from app import db

class Status(db.Model):
    __tablename__ = "status"
    id = db.Column(db.Integer, primary_key=True, index=True)
    codigo = db.Column('codigo_status', db.String, unique=True, nullable=False)
    nome = db.Column('nome_status', db.String, nullable=False)
