# GETBM2-REFACTOR-CRITICAL
# Status: Pendente
# Escopo: Protecao de endpoints e recuperacao da identidade autenticada.
#
# Conceitos potencialmente preservaveis:
# - decorator central para exigir autenticacao;
# - suporte a token em cookie ou Authorization Bearer;
# - armazenamento da identidade no contexto da requisicao;
# - retorno HTTP 401 quando a autenticacao e invalida;
# - separacao entre autenticacao e logica das rotas.
#
# Problemas e riscos do legado:
# - autenticacao nao representa autorizacao por Projeto;
# - o decorator somente valida o token e libera a operacao;
# - superusuario e representado por usuario_id=0 fora do banco;
# - atributo dinamico e gravado diretamente no objeto request;
# - payload e acessado sem contrato ou validacao adicional;
# - Usuario pode nao existir, estar inativo ou ter sido removido;
# - token pode vir simultaneamente de cookie e Authorization;
# - nao existe tratamento centralizado e padronizado de erros;
# - nao existe protecao CSRF definida para autenticacao por cookie.
#
# Direcao 2.0:
# - separar autenticacao de autorizacao;
# - armazenar identidade e contexto somente em flask.g;
# - validar existencia e situacao do Usuario quando aplicavel;
# - validar acesso ao Projeto em toda operacao contextual;
# - suportar papel definido por Usuario + Projeto;
# - tratar Projeto arquivado como somente consulta;
# - eliminar o bypass de superusuario com identidade ficticia;
# - definir uma fonte preferencial de token;
# - revisar cookie, Bearer, CORS e CSRF em conjunto;
# - padronizar respostas 401, 403, 404 e demais erros da API;
# - registrar logs tecnicos sem expor token ou credenciais;
# - criar testes contra acesso cruzado entre Projetos.
#
# Pendencia relacionada: L07.
# Acao atual: preservar o padrao de decorator;
# reconstruir autenticacao e autorizacao antes do uso produtivo.

from flask import request, g
from functools import wraps
from app.auth.token_service import validar_token
from app.models.admin.usuario_model import Usuario

def login_requerido(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        # Primeiro tenta obter o token do cookie
        token = request.cookies.get('token')

        # Se não estiver no cookie, tenta no cabeçalho Authorization
        if not token:
            auth_header = request.headers.get('Authorization')
            if auth_header and auth_header.startswith('Bearer '):
                token = auth_header.split(' ')[1]

        if not token:
            return {'erro': 'Token ausente'}, 401

        payload = validar_token(token)
        if not payload:
            return {'erro': 'Token inválido ou expirado'}, 401

        g.usuario_id = payload['usuario_id']
        request.is_superuser = payload.get('is_superuser', False)

        return f(*args, **kwargs)
    return wrapper


















def obter_usuario_logado():
    """
    Retorna o usuário logado com base no ID armazenado em g.usuario_id.
    Retorna None se for superusuário (ID 0) ou se o usuário não for encontrado.
    """
    if g.usuario_id == 0:
        return None  # Superusuário não está no banco

    return Usuario.query.get(g.usuario_id)