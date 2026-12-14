// GETBM2-REFACTOR
// Status: Pendente
// Escopo: Comportamento visual do menu legado.
//
// Motivo:
// - manipulacao direta do DOM pertence ao frontend Flask legado;
// - o App Shell sera reconstruido em React + Ant Design;
// - a navegacao vigente possui menu lateral persistente, expansivel
//   e recolhivel, com grupos funcionais definidos.
//
// Direcao 2.0:
// - substituir pelo Layout/Sider/Menu do Ant Design;
// - controlar expansao e estado ativo pelo React;
// - respeitar uma entrada por modulo;
// - nao criar submenus para operacoes CRUD;
// - preservar Parametrizacoes e Configuracoes como grupos expansiveis.
//
// Acao atual: preservar apenas como referencia historica;
// nao reutilizar diretamente.

function toggleSubmenuUsuario() {
    const submenu = document.getElementById('submenu-usuario');
    submenu.classList.toggle('oculto');
}
