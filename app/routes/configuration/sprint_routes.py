# GETBM2-REFACTOR
# Status: Pendente
# Escopo: Rotas HTML legadas de parametrizacao de Sprint.
#
# Conceitos potencialmente preservaveis:
# - consulta de Sprints ativas;
# - ordenacao por data de inicio;
# - inativacao logica em vez de exclusao fisica;
# - cadastro de ciclo com data inicial e duracao.
#
# Motivo da revisao:
# - a interface sera implementada em React;
# - estas rotas dependem de render_template, request.form e redirect;
# - Sprint passa a pertencer obrigatoriamente ao Projeto;
# - o ciclo futuro exige periodo, situacao e validacoes adicionais;
# - Sprint e Planejamento da US em Sprint sao conceitos distintos.
#
# Direcao 2.0:
# - descontinuar as rotas HTML quando o modulo React for implementado;
# - reconstruir a parametrizacao como API REST;
# - validar Projeto ativo e autorizacao;
# - impedir sobreposicao de periodos no mesmo Projeto;
# - preservar a regra de dias uteis de segunda a sexta-feira;
# - revisar a forma de calculo da data final;
# - registrar criacao, alteracao, inicio, encerramento,
#   cancelamento ou inativacao no Historico;
# - tratar alteracao de Sprint iniciada como operacao excepcional;
# - manter separado o Planejamento da US em Sprint.
#
# Pendencias relacionadas: L01 e L06.
# Acao atual: preservar como referencia; nao refatorar ainda.

from flask import Blueprint, render_template, request, redirect, url_for
from app.models import Sprint
from app import db
from datetime import datetime

sprint_bp = Blueprint('sprint_bp', __name__)

# ✅ ROTA PARA LISTAR SPRINTS ATIVAS
@sprint_bp.route('/sprint')
def sprint():
    sprints = Sprint.query.filter_by(ativo=True).order_by(Sprint.data_inicio.desc()).all()
    return render_template('configuration/sprint.html', sprints=sprints)

# ✅ ROTA PARA CADASTRAR SPRINT
@sprint_bp.route('/cadastrar-sprint', methods=['POST'])
def cadastrar_sprint():
    nome = request.form['sprint']
    data_inicio = datetime.strptime(request.form['data_inicio'], '%Y-%m-%d').date()
    duracao = int(request.form['duracao'])

    nova_sprint = Sprint(nome=nome, data_inicio=data_inicio, duracao=duracao)
    db.session.add(nova_sprint)
    db.session.commit()

    return redirect(url_for('sprint_bp.sprint'))

# ✅ ROTA PARA EXCLUSÃO LÓGICA DE SPRINT
@sprint_bp.route('/excluir-sprint/<int:id>', methods=['POST'])
def excluir_sprint(id):
    sprint = Sprint.query.get_or_404(id)
    sprint.ativo = False
    db.session.commit()
    return redirect(url_for('sprint_bp.sprint'))
