# GETBM2-LEGACY-REVIEW
# Status: Pendente
# Escopo: Rota legada do Organograma.
#
# Motivo:
# o conceito antigo de Organograma foi superado pelo modulo Diagrama
# do GetBM 2.0. Esta rota apenas renderiza a interface HTML antiga,
# mas os scripts associados podem conter algoritmos reutilizaveis.
#
# Direcao 2.0:
# - substituir Organograma pelo modulo Diagrama;
# - implementar a visualizacao no frontend com React Flow;
# - derivar o Diagrama da mesma base persistida do Backlog;
# - representar Projeto, Ramos, Funcionalidades e User Stories;
# - nao manter cadastro ou estrutura paralela para o Diagrama;
# - nao permitir movimentacao estrutural por drag-and-drop no MVP;
# - preservar filtros, navegacao ou algoritmos legados somente
#   quando forem compativeis com o dominio vigente;
# - revisar os arquivos JavaScript relacionados antes do descarte.
#
# Acao atual: preservar como referencia ate a auditoria de static/js.

from flask import Blueprint, render_template

organograma_bp = Blueprint('organograma_bp', __name__)

@organograma_bp.route('/organograma')
def organograma():
    return render_template('management/organograma.html')
