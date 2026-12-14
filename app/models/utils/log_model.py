# GETBM2-REFACTOR-CRITICAL
# Status: Pendente
# Escopo: Historico e auditoria funcional.
#
# Conceito preservado:
# - registrar alteracoes persistidas relevantes da aplicacao.
#
# Motivo da revisao:
# o model legado de LogAuditoria nao representa integralmente
# os requisitos de rastreabilidade do dominio GetBM 2.0.
#
# Direcao 2.0:
# - vincular o evento ao Projeto;
# - identificar entidade e registro afetado;
# - registrar evento e, quando aplicavel, campo alterado;
# - preservar valor anterior e novo valor;
# - identificar Usuario responsavel;
# - registrar data e hora;
# - suportar justificativa quando exigida pela operacao;
# - permitir historico contextual e historico geral do Projeto;
# - nao registrar ruido de navegacao ou operacoes sem persistencia;
# - manter auditoria funcional separada de logs tecnicos.
#
# Fonte: Mapa de Dominio GetBM 2.0 v1.1.
# Acao atual: preservar o conceito; reconstruir model posteriormente.

from datetime import datetime
from app import db

class LogAuditoria(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tabela = db.Column(db.String(50), nullable=False)
    acao = db.Column(db.String(20), nullable=False)
    id_registro = db.Column(db.Integer, nullable=False)
    dados_anteriores = db.Column(db.Text, nullable=True)
    data_acao = db.Column(db.DateTime, default=datetime.utcnow)
