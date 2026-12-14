# GETBM2-REFACTOR
# Status: Pendente
# Escopo: Modelo Usuario.
# Motivo: Usuario permanece como entidade global, mas seus vinculos,
# contexto de Projeto e responsabilidades de autenticacao serao revistos.
#
# Direcao 2.0:
# - preservar o conceito de Usuario global;
# - revisar relacionamento com Projetos;
# - suportar Projeto padrao;
# - separar identidade global de papel contextual no Projeto;
# - revisar autenticacao somente no recorte correspondente.
#
# Pendencia relacionada: L07.
# Acao atual: preservar conceito; nao refatorar ainda.

from app import db
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    codigo_usuario = db.Column(db.String(10), unique=True, nullable=False)
    nome_usuario = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=True)
    telefone = db.Column(db.String(20), nullable=True)
    ativo = db.Column(db.Boolean, default=True)
    senha_hash = db.Column(db.String(255))  # ✅ ESSENCIAL PARA PERSISTIR A SENHA

    projetos = db.relationship('Projeto', secondary='usuario_projeto', backref='usuarios')    

    def __repr__(self):
        return f"<Usuario {self.codigo_usuario} - {self.nome_usuario}>"