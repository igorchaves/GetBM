# GETBM2-REFACTOR
# Status: Pendente
# Escopo: Rota de navegacao legada de Funcionalidades.
#
# Motivo:
# esta rota apenas renderiza a interface HTML antiga e nao representa
# a Estrutura Funcional vigente do GetBM 2.0.
#
# Direcao 2.0:
# - substituir a tela legada pelo modulo React de Estrutura Funcional;
# - implementar APIs para Ramos recursivos e Funcionalidades;
# - respeitar Projeto ativo, autorizacao e isolamento;
# - manter Funcionalidade vinculada a um Ramo;
# - impedir vinculo direto de User Story com Ramo;
# - registrar eventos persistidos relevantes no Historico;
# - nao transportar esta rota como endpoint funcional.
#
# Pendencias relacionadas: L09 e L11.
# Acao atual: preservar apenas como referencia historica.

from flask import Blueprint, render_template

funcionalidades_bp = Blueprint('funcionalidades_bp', __name__)

@funcionalidades_bp.route('/funcionalidades')
def funcionalidades():
    return render_template('configuration/funcionalidades.html')
