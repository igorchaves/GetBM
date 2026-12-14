# GETBM2-REFACTOR
# Status: Pendente
# Escopo: Registro central das rotas legadas.
#
# Conceito preservado:
# - manter organizacao modular do backend por responsabilidades.
#
# Motivo da revisao:
# - este arquivo agrega rotas HTML, navegacao e APIs na mesma estrutura;
# - Flask deixara de renderizar a interface do GetBM 2.0;
# - o frontend React assumira navegacao, telas e componentes;
# - o backend Flask sera reorganizado prioritariamente como API REST.
#
# Direcao 2.0:
# - preservar modularizacao como principio;
# - reorganizar Blueprints conforme responsabilidades da API;
# - remover progressivamente Blueprints exclusivos de renderizacao HTML;
# - separar claramente API, seguranca, dominio e responsabilidades tecnicas;
# - adotar prefixo consistente para endpoints REST, por exemplo /api;
# - manter validacao de Projeto e autorizacao no backend;
# - nao transportar automaticamente a estrutura atual de pastas e Blueprints;
# - evitar criar camadas ou Blueprints sem responsabilidade real.
#
# Acao atual: preservar como referencia arquitetural;
# reconstruir durante a fundacao do backend GetBM 2.0.

from app.routes.admin import usuario_bp, projeto_bp
from app.routes.configuration import status_bp, categoria_bp, funcionalidades_bp, sprint_bp, api_sprint_bp
from app.routes.home import home_bp
from app.routes.management import backlog_bp, organograma_bp
from app.routes.auth import auth_bp


def register_routes(app):
    app.register_blueprint(auth_bp)
    app.register_blueprint(home_bp)
    app.register_blueprint(backlog_bp)
    app.register_blueprint(categoria_bp)
    app.register_blueprint(funcionalidades_bp)
    app.register_blueprint(organograma_bp)
    app.register_blueprint(projeto_bp)
    app.register_blueprint(sprint_bp)
    app.register_blueprint(status_bp)
    app.register_blueprint(usuario_bp)
    app.register_blueprint(api_sprint_bp)
 
