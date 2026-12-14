# GETBM2-LEGACY-REVIEW
# Status: Pendente
# Escopo: API legada de parametrizacao de Sprint.
#
# Conceitos potencialmente reutilizaveis:
# - endpoints JSON para listar, cadastrar e inativar Sprints;
# - uso de codigos HTTP;
# - conversao explicita das datas recebidas;
# - inativacao logica;
# - ordenacao por data de inicio.
#
# Motivo da revisao:
# - Sprint deve pertencer ao Projeto ativo;
# - nao existe validacao de acesso ou autorizacao;
# - nao existe validacao de sobreposicao;
# - a API utiliza duracao como entrada sem contrato vigente aprovado;
# - nao existe Historico;
# - erros tecnicos sao devolvidos diretamente ao cliente;
# - nao existe rollback explicito em falha.
#
# Direcao 2.0:
# - avaliar esta estrutura como referencia para a nova API REST;
# - receber ou resolver o contexto do Projeto com autorizacao;
# - definir contrato de inicio, termino, duracao e situacao;
# - preservar dias uteis como segunda a sexta-feira;
# - validar datas e sobreposicao no mesmo Projeto;
# - diferenciar inativacao, cancelamento, inicio e encerramento;
# - registrar eventos funcionais no Historico;
# - aplicar rollback e respostas de erro padronizadas;
# - nao retornar str(exception) diretamente ao frontend;
# - manter Sprint separada do Planejamento da US em Sprint.
#
# Pendencias relacionadas: L01 e L06.
# Acao atual: preservar como referencia tecnica;
# reconstruir o contrato antes da implementacao.

from flask import Blueprint, request, jsonify
from app import db
from app.models import Sprint
from datetime import datetime

api_sprint_bp = Blueprint('api_sprint_bp', __name__)

# ✅ GET: Listar sprints ativas
@api_sprint_bp.route('/api/sprints', methods=['GET'])
def listar_sprints():
    sprints = Sprint.query.filter_by(ativo=True).order_by(Sprint.data_inicio.desc()).all()
    return jsonify([s.to_dict() for s in sprints])

# ✅ POST: Cadastrar nova sprint
@api_sprint_bp.route('/api/sprints', methods=['POST'])
def cadastrar_sprint():
    data = request.json
    try:
        nome = data['sprint']
        data_inicio = datetime.strptime(data['data_inicio'], '%Y-%m-%d').date()
        duracao = int(data['duracao'])

        nova_sprint = Sprint(nome=nome, data_inicio=data_inicio, duracao=duracao)
        db.session.add(nova_sprint)
        db.session.commit()

        return jsonify({'message': 'Sprint cadastrada com sucesso'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# ✅ DELETE: Exclusão lógica de sprint
@api_sprint_bp.route('/api/sprints/<int:id>', methods=['DELETE'])
def excluir_sprint(id):
    sprint = Sprint.query.get_or_404(id)
    sprint.ativo = False
    db.session.commit()
    return jsonify({'message': 'Sprint excluída com sucesso'})
