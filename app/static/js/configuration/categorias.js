// GETBM2-REFACTOR-CRITICAL
// Status: Pendente
// Escopo: Interface e operacoes legadas de Categoria.
//
// Conceitos potencialmente preservaveis:
// - consulta do catalogo de Categorias;
// - cadastro e feedback de estado vazio;
// - atualizacao da lista apos persistencia.
//
// Problemas do legado:
// - Categorias nao sao filtradas pelo Projeto ativo;
// - existe exclusao fisica;
// - nao existe tratamento de Categoria em uso;
// - nao existe conceito de inativacao;
// - validacao de campos ocorre apenas na interface;
// - codigo e nome nao devem ser transportados como contrato
//   definitivo sem refinamento funcional.
//
// Direcao 2.0:
// - reconstruir em React + TypeScript + Ant Design;
// - carregar somente Categorias do Projeto ativo;
// - manter validacoes de experiencia no frontend;
// - garantir validacoes definitivas na API;
// - suportar criar, renomear, consultar utilizacao e inativar;
// - impedir exclusao de Categoria em uso;
// - preservar Categoria inativa nas USs existentes;
// - impedir novos vinculos com Categoria inativa;
// - registrar alteracoes persistidas relevantes no Historico;
// - substituir manipulacao direta do DOM e alert/confirm
//   por componentes e estados do Ant Design.
//
// Acao atual: preservar como referencia funcional;
// nao reutilizar diretamente.

document.addEventListener('DOMContentLoaded', function () {
    const codigoInput = document.getElementById('codigo');
    const nomeInput = document.getElementById('nome');
    const btnAdicionar = document.getElementById('btnAdicionar');
    const btnLimpar = document.getElementById('btnLimpar');
    const tabelaCategorias = document.getElementById('tabelaCategorias').getElementsByTagName('tbody')[0];

    function carregarCategorias() {
        fetch('/api/categorias')
            .then(response => response.json())
            .then(data => {
                tabelaCategorias.innerHTML = '';

                if (data.length === 0) {
                    const row = tabelaCategorias.insertRow();
                    const cell = row.insertCell(0);
                    cell.colSpan = 3;
                    cell.style.textAlign = 'center';
                    cell.textContent = 'Nenhuma categoria cadastrada.';
                    return;
                }

                data.forEach(categoria => {
                    const row = tabelaCategorias.insertRow();
                    row.innerHTML = `
                        <td>${categoria.codigo}</td>
                        <td>${categoria.nome}</td>
                        <td>
                            <form onsubmit="return excluirCategoria(${categoria.id})" style="display:inline;">
                                <button type="submit" class="btn-icon-only" onclick="return confirm('Deseja realmente excluir esta categoria?')">
                                    <i class="fas fa-trash-alt btn-remover"></i>
                                </button>
                            </form>
                        </td>
                    `;
                });
            });
    }

    btnAdicionar.addEventListener('click', function () {
        const codigo = codigoInput.value.trim();
        const nome = nomeInput.value.trim();

        if (!codigo || !nome) {
            alert('Preencha todos os campos.');
            return;
        }

        fetch('/api/categorias', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ codigo, nome })
        })
        .then(response => {
            if (!response.ok) {
                throw new Error('Erro ao adicionar categoria.');
            }
            return response.json();
        })
        .then(() => {
            carregarCategorias();
            limparFormulario();
        })
        .catch(error => {
            alert(error.message);
        });
    });

    function limparFormulario() {
        codigoInput.value = '';
        nomeInput.value = '';
    }

    btnLimpar.addEventListener('click', limparFormulario);

    // Função global para exclusão
    window.excluirCategoria = function (id) {
        fetch(`/api/categorias/${id}`, {
            method: 'DELETE'
        })
        .then(response => {
            if (!response.ok) {
                throw new Error('Erro ao excluir categoria.');
            }
            return response.json();
        })
        .then(() => {
            carregarCategorias();
        })
        .catch(error => {
            alert(error.message);
        });

        return false; // impede o envio do formulário
    };

    carregarCategorias();
});
