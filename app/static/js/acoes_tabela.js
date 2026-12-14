// GETBM2-REFACTOR
// Status: Pendente
// Escopo: Menu de acoes das tabelas do frontend legado.
//
// Motivo:
// - este arquivo implementa apenas comportamento visual por manipulacao direta do DOM;
// - o frontend do GetBM 2.0 sera reconstruido em React + TypeScript + Ant Design;
// - os modulos com grid terao acoes contextuais por registro.
//
// Direcao 2.0:
// - substituir dropdown manual por componentes Ant Design;
// - utilizar Table para grids e Dropdown/Menu quando aplicavel;
// - manter as acoes dentro da tela principal do modulo;
// - nao criar submenus de navegacao para operacoes CRUD;
// - controlar abertura, estado e permissoes pela aplicacao React;
// - manter autorizacao real das operacoes no backend;
// - nao transportar querySelector, style.display ou listeners globais.
//
// Acao atual: preservar somente como referencia visual;
// nao reutilizar diretamente.

document.addEventListener('click', function (e) {
    const isDropdownButton = e.target.closest('.dropdown-toggle');
    const dropdowns = document.querySelectorAll('.dropdown-menu');

    // Fecha todos os menus
    dropdowns.forEach(menu => {
        menu.style.display = 'none';
    });

    // Se clicou no botão de dropdown, abre o menu correspondente
    if (isDropdownButton) {
        const menu = isDropdownButton.nextElementSibling;
        if (menu) {
            menu.style.display = 'block';
        }
    }
});
