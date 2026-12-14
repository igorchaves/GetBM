# GETBM2-REFACTOR
# Status: Pendente
# Escopo: Agregacao dos models legados.
#
# Motivo:
# este arquivo representa o conjunto de entidades persistentes da versao
# anterior e sera reconstruido conforme o novo modelo de dominio.
#
# Direcao 2.0:
# - nao utilizar esta lista como baseline do novo banco;
# - preservar apenas conceitos validados na analise do legado;
# - incorporar as entidades definidas pelo dominio vigente;
# - revisar os imports somente quando os novos models forem implementados.
#
# Fonte: Mapa de Dominio GetBM 2.0 v1.1.
# Acao atual: preservar como referencia; nao refatorar ainda.


from .admin import Backlog, Projeto, Seguimento, Usuario, UsuarioProjeto
from .configuration import Categoria, Sprint, Status
from .utils import LogAuditoria

__all__ = [
    'Backlog', 'Projeto', 'Seguimento', 'Usuario', 'UsuarioProjeto',
    'Categoria', 'Sprint', 'Status', 'LogAuditoria'
]