# GETBM2-REFACTOR-CRITICAL
# Status: Pendente
# Escopo: Emissao e validacao de tokens de autenticacao.
#
# Conceitos potencialmente preservaveis:
# - token assinado no backend;
# - identificacao do Usuario autenticado;
# - registro de emissao e expiracao;
# - algoritmo definido explicitamente;
# - segredo obtido por variavel de ambiente.
#
# Problemas criticos do legado:
# - existe uma chave padrao insegura quando SECRET_KEY nao e informada;
# - qualquer ambiente sem configuracao explicita utiliza segredo previsivel;
# - o token representa um superusuario fora do cadastro persistente;
# - nao existe estrategia de renovacao ou revogacao;
# - nao existe identificador unico da sessao ou do token;
# - validacao retorna apenas sucesso ou falha, sem diagnostico controlado;
# - expiracao fixa de duas horas nao possui regra funcional aprovada.
#
# Direcao 2.0:
# - impedir inicializacao sem segredo seguro no ambiente produtivo;
# - remover qualquer fallback de chave previsivel;
# - vincular a identidade a um Usuario persistido;
# - eliminar o superusuario representado por usuario_id=0;
# - definir claims minimas e evitar dados desnecessarios no token;
# - avaliar expiracao, renovacao, revogacao e logout;
# - diferenciar token invalido, expirado e revogado no backend,
#   sem expor detalhes sensiveis ao cliente;
# - integrar autenticacao futura ao contexto de Projetos permitidos;
# - manter autorizacao por Projeto fora do token quando a informacao
#   puder ficar desatualizada;
# - criar testes de assinatura, expiracao, adulteracao e configuracao.
#
# Pendencia relacionada: L07.
# Acao atual: preservar como referencia tecnica;
# nao reutilizar sem revisao de seguranca.

import jwt
from datetime import datetime, timezone, timedelta
import os

SECRET_KEY = os.getenv('SECRET_KEY', 'chave-padrao-insegura')

def gerar_token(usuario_id, is_superuser=False):
    payload = {
        'usuario_id': usuario_id,
        'is_superuser': is_superuser,
        'iat': datetime.now(timezone.utc),
        'exp': datetime.now(timezone.utc) + timedelta(hours=2)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm='HS256')

def validar_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return payload  # Retorna o dicionário completo
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

