# GETBM2-REFACTOR-CRITICAL
# Status: Pendente
# Escopo: Rotas legadas de Categoria.
#
# Conceitos potencialmente preservaveis:
# - endpoints JSON para consulta e cadastro;
# - Categoria como classificacao da User Story;
# - uso de transacao para persistencia.
#
# Motivo da revisao:
# - Categoria passa a pertencer obrigatoriamente a um Projeto;
# - toda operacao deve respeitar o Projeto ativo;
# - o legado permite exclusao fisica sem verificar utilizacao;
# - nao ha validacao de autorizacao, unicidade, campos ou referencias;
# - a rota mistura renderizacao HTML e operacoes de API.
#
# Direcao 2.0:
# - reconstruir como API REST;
# - filtrar Categorias pelo Projeto ativo;
# - validar acesso do Usuario ao Projeto;
# - impedir exclusao de Categoria em uso;
# - substituir exclusao por inativacao quando aplicavel;
# - preservar Categoria inativa nas User Stories existentes;
# - bloquear novos vinculos com Categoria inativa;
# - registrar criacao, renomeacao e inativacao no Historico;
# - implementar rollback e respostas de erro padronizadas;
# - nao expor detalhes tecnicos diretamente na resposta.
#
# Acao atual: preservar como referencia; reconstruir posteriormente.

from flask import Blueprint, render_template, request, jsonify
from app import db
from app.models.configuration.categorias_model import Categoria  # ajuste conforme o nome real do model

categoria_bp = Blueprint('categoria_bp', __name__)

@categoria_bp.route('/categoria')
def categoria():
    return render_template('configuration/categoria.html')

# Rota para listar categorias (GET)
@categoria_bp.route('/api/categorias', methods=['GET'])
def listar_categorias():
    categorias = Categoria.query.order_by(Categoria.id.asc()).all()
    return jsonify([
        {"id": c.id, "codigo": c.codigo, "nome": c.nome}
        for c in categorias
    ])

# Rota para adicionar nova categoria (POST)
@categoria_bp.route('/api/categorias', methods=['POST'])
def adicionar_categoria():
    data = request.json
    nova_categoria = Categoria(
        codigo=data.get('codigo'),
        nome=data.get('nome')
    )
    db.session.add(nova_categoria)
    db.session.commit()
    return jsonify({"message": "Categoria adicionada com sucesso!"}), 201

# Rota para excluir categoria (DELETE)
@categoria_bp.route('/api/categorias/<int:id>', methods=['DELETE'])
def excluir_categoria(id):
    categoria = Categoria.query.get_or_404(id)
    db.session.delete(categoria)
    db.session.commit()
    return jsonify({"message": "Categoria excluída com sucesso!"})
