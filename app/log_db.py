# GETBM2-REFACTOR-CRITICAL
# Status: Pendente
# Escopo: Logging tecnico de operacoes de persistencia.
#
# Conceito preservavel:
# - observabilidade de operacoes persistidas;
# - logging centralizado;
# - utilizacao de eventos do SQLAlchemy quando houver necessidade real.
#
# Problemas do legado:
# - registra instance.__dict__, podendo incluir dados internos ou sensiveis;
# - logging indiscriminado de INSERT/UPDATE/DELETE pode gerar ruido;
# - log tecnico e auditoria funcional nao possuem a mesma finalidade;
# - dependencia de arquivo local logs/operacoes_banco.log;
# - handlers podem ser adicionados repetidamente em reinicializacoes;
# - nao existe estrategia estruturada de contexto, correlacao ou ambiente.
#
# Direcao 2.0:
# - separar Historico funcional de logging tecnico;
# - nao utilizar logs SQL como substitutos da auditoria de negocio;
# - evitar registrar credenciais, tokens ou dados sensiveis;
# - preferir logging estruturado;
# - utilizar stdout/stderr como destino padrao quando apropriado;
# - configurar nivel e handlers por ambiente;
# - registrar eventos tecnicos realmente uteis;
# - implementar Historico funcional explicitamente nas operacoes de dominio.
#
# Acao atual: preservar somente como referencia tecnica;
# reconstruir observabilidade posteriormente.

import logging
from sqlalchemy import event
from app import db

# Logger para terminal e arquivo
logger = logging.getLogger('sqlalchemy')
logger.setLevel(logging.INFO)

# Log no terminal
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# Log em arquivo
file_handler = logging.FileHandler('logs/operacoes_banco.log')
file_handler.setLevel(logging.INFO)

# Formatação
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
console_handler.setFormatter(formatter)
file_handler.setFormatter(formatter)

# Adiciona handlers
logger.addHandler(console_handler)
logger.addHandler(file_handler)

@event.listens_for(db.session, 'after_flush')
def log_operacoes(session, flush_context):
    for instance in session.new:
        logger.info(f"[INSERT] {instance.__class__.__name__} - {instance.__dict__}")
    for instance in session.dirty:
        if session.is_modified(instance):
            logger.info(f"[UPDATE] {instance.__class__.__name__} - {instance.__dict__}")
    for instance in session.deleted:
        logger.info(f"[DELETE] {instance.__class__.__name__} - {instance.__dict__}")
