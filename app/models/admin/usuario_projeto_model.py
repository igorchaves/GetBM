# GETBM2-REFACTOR-CRITICAL
# Status: Pendente
# Escopo: Vinculo Usuario x Projeto.
# Motivo: no dominio vigente, o vinculo representa Acesso ao Projeto
# e deve considerar Usuario + Projeto + papel contextual.
#
# Direcao 2.0:
# - revisar este model como entidade de acesso ao Projeto;
# - garantir isolamento entre Projetos;
# - suportar papel contextual quando a politica for definida;
# - nao antecipar permissoes ou regras ainda pendentes.
#
# Pendencia relacionada: L07 - Politica de autorizacao e vinculos.
# Acao atual: preservar conceito; nao refatorar ainda.

from app import db

class UsuarioProjeto(db.Model):
    __tablename__ = 'usuario_projeto'

    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)
    projeto_id = db.Column(db.Integer, db.ForeignKey('projeto.id'), nullable=False)