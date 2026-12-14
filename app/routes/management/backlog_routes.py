# GETBM2-REFACTOR
# Status: Pendente
# Escopo: Rota de navegacao legada do Backlog.
#
# Motivo:
# esta rota apenas renderiza a interface HTML antiga e nao contem
# regras de negocio reutilizaveis.
#
# Direcao 2.0:
# - substituir a interface por React + TypeScript + Ant Design;
# - Flask nao renderizara a tela do Backlog;
# - reconstruir o backend como APIs REST para User Stories;
# - respeitar Projeto ativo, autorizacao e isolamento;
# - suportar consulta, busca, filtros, ordenacao e paginacao;
# - suportar cadastro, detalhes, edicao e arquivamento;
# - preservar autoria e Historico das operacoes persistidas;
# - nao transportar esta rota como endpoint funcional.
#
# Acao atual: preservar apenas como referencia historica.

from flask import Blueprint, render_template

backlog_bp = Blueprint('backlog_bp', __name__)

@backlog_bp.route('/backlog')
def backlog():
    return render_template('management/backlog.html')
