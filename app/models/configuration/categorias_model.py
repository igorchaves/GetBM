# GETBM2-REFACTOR
# Status: Pendente
# Escopo: Modelo Categoria.
# Motivo: Categoria permanece no GetBM 2.0, mas passa a pertencer
# ao contexto de um Projeto e deve preservar referencias historicas.
#
# Direcao 2.0:
# - vincular Categoria ao Projeto;
# - revisar unicidade atualmente global;
# - suportar inativacao sem perda dos vinculos existentes;
# - impedir novos vinculos com Categoria inativa;
# - garantir que US e Categoria pertençam ao mesmo Projeto;
# - registrar alteracoes relevantes no historico.
#
# Fonte: Mapa de Dominio GetBM 2.0 v1.1.
# Acao atual: preservar conceito; reconstruir model posteriormente.


from app import db

class Categoria(db.Model):
    __tablename__ = "categorias"
    id = db.Column(db.Integer, primary_key=True, index=True)
    codigo = db.Column('codigo_categoria', db.String(20), unique=True, nullable=False)
    nome = db.Column('nome_categoria', db.String(100), nullable=False)
