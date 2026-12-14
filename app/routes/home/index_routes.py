# GETBM2-REFACTOR
# Status: Pendente
# Escopo: Entrada e Home legadas da aplicacao.
#
# Motivo:
# - Flask nao sera responsavel pela renderizacao da interface no GetBM 2.0;
# - a rota /home representa a navegacao antiga baseada em templates;
# - a entrada futura dependera de Usuario, Projetos permitidos,
#   Projeto padrao e Projeto ativo;
# - o App Shell e a navegacao serao responsabilidades do frontend React.
#
# Direcao 2.0:
# - descontinuar render_template para a interface principal;
# - deixar o frontend React controlar navegacao e rotas visuais;
# - expor pelo backend somente APIs necessarias ao contexto;
# - carregar Projeto padrao quando valido;
# - suportar Projeto ativo distinto do Projeto padrao;
# - validar acesso e isolamento por Projeto no backend;
# - tratar Usuario sem Projeto e Projeto padrao invalido;
# - revisar o redirecionamento inicial quando a autenticacao real for implementada;
# - substituir logging.basicConfig local por estrategia centralizada
#   de logging tecnico.
#
# Pendencia relacionada: L07.
# Acao atual: preservar apenas como referencia historica;
# reconstruir fluxo de entrada posteriormente.

from flask import Blueprint, render_template
from app.auth.auth_utils import login_requerido
from flask import redirect
import logging
logging.basicConfig(level=logging.DEBUG)

home_bp = Blueprint('home_bp', __name__)

@home_bp.route('/')
def redirecionar_para_login():
    return redirect('/auth/login')

@home_bp.route('/home')
@login_requerido
def index():
    logging.debug(">>> Entrou na rota /home")
    return render_template('home/index.html')
