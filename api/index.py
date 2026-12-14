# GETBM2-LEGACY-REVIEW
# Status: Pendente
# Escopo: Adaptador de deploy serverless do backend Flask legado.
#
# Conceito preservavel:
# - expor a Application Factory Flask por um entry point
#   compativel com o ambiente de hospedagem.
#
# Motivo da revisao:
# - este arquivo pertence a estrategia antiga de deploy do Flask
#   como funcao serverless;
# - o frontend GetBM 2.0 tera deploy independente em React/Vite;
# - o provedor definitivo do backend ainda nao foi aprovado;
# - o backend futuro sera uma API REST independente da interface.
#
# Direcao 2.0:
# - nao acoplar a nova fundacao do backend a Vercel;
# - preservar create_app() como conceito;
# - definir o entry point definitivo somente quando a hospedagem
#   do backend for escolhida;
# - utilizar adaptador especifico do provedor somente se necessario;
# - manter o backend portavel entre execucao local e hospedagem futura.
#
# Acao atual: preservar apenas como referencia de deploy;
# nao transportar automaticamente para a nova estrutura.

from app import create_app

app = create_app()

def handler(environ, start_response):
    return app.wsgi_app(environ, start_response)
