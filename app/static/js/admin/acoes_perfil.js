// GETBM2-LEGACY-REVIEW
// Status: Pendente
// Escopo: Perfil, Projetos associados e comportamento visual legado.
//
// Conceitos potencialmente preservaveis:
// - separacao visual entre Perfil e Seguranca;
// - selecao de Projeto associado;
// - validacao de confirmacao de senha;
// - protecao contra remocao de determinado vinculo selecionado.
//
// Motivo da revisao:
// - a interface sera reconstruida em React + TypeScript + Ant Design;
// - manipulacao direta de DOM nao sera transportada;
// - Usuario x Projeto passa a representar Acesso ao Projeto;
// - Projeto padrao e Projeto ativo sao conceitos distintos;
// - regras de acesso nao podem depender apenas do frontend.
//
// Direcao 2.0:
// - reconstruir comportamento com componentes e estado React;
// - usar componentes Ant Design para Tabs, Select, Form e confirmacoes;
// - separar Meu Perfil, Projeto padrao e administracao de acessos;
// - validar regras definitivas de acesso no backend;
// - revisar significado historico do radio/grupo selecionado;
// - nao transportar HTML dinamico via innerHTML;
// - manter somente validacoes de experiencia no frontend.
//
// Pendencia relacionada: L07.
// Acao atual: preservar como referencia funcional;
// nao reutilizar diretamente no frontend React.

function abrirAbaPerfil() {
    document.getElementById('abaPerfil').classList.add('active');
    document.getElementById('abaSeguranca').classList.remove('active');

    const botoes = document.querySelectorAll('.perfil-tab-button');
    botoes[0].classList.add('active');
    botoes[1].classList.remove('active');
}

function abrirAbaSeguranca() {
    document.getElementById('abaPerfil').classList.remove('active');
    document.getElementById('abaSeguranca').classList.add('active');

    const botoes = document.querySelectorAll('.perfil-tab-button');
    botoes[0].classList.remove('active');
    botoes[1].classList.add('active');
}


function adicionarGrupoAcesso() {
    const container = document.getElementById('gruposAcessoContainer');
    const novoGrupo = document.createElement('div');
    novoGrupo.className = 'perfil-grupo-acesso-item';

    novoGrupo.innerHTML = `
        <input type="radio" name="grupoAcessoSelecionado" />

        <!-- Campo visível com autocomplete -->
        <input type="text"
               name="projetosSelecionadosNomes[]"
               placeholder="Nome do Projeto"
               class="input-projeto"
               list="projetosDisponiveis"
               oninput="atualizarProjetoSelecionado(this)" />

        <!-- Campo oculto com o ID do projeto -->
        <input type="hidden" name="projetosSelecionados[]" value="" />

        <i class="fas fa-info-circle icon-detalhes"
           onclick="abrirModalDetalhesProjeto(this)"
           data-modal-target="modalProjeto"></i>

        <button type="button" class="btn-remover" onclick="removerGrupoAcesso(this)">
            <i class="fas fa-trash-alt"></i>
        </button>
    `;

    container.appendChild(novoGrupo);
}

function removerGrupoAcesso(botao) {
    const container = document.getElementById('gruposAcessoContainer');
    const item = botao.parentElement;
    const itens = container.querySelectorAll('.perfil-grupo-acesso-item');
    const radioSelecionado = container.querySelector('input[type="radio"]:checked');

    if (itens.length <= 1) {
        alert("Você não pode remover o último grupo de acesso.");
        return;
    }

    if (item.contains(radioSelecionado)) {
        alert("Você não pode remover o grupo de acesso selecionado.");
        return;
    }

    item.remove();
}

function atualizarProjetoSelecionado(input) {
    const datalist = document.getElementById('projetosDisponiveis');
    const hiddenInput = input.parentElement.querySelector('input[type="hidden"]');
    const valorDigitado = input.value;

    const optionSelecionada = Array.from(datalist.options).find(opt => opt.value === valorDigitado);
    hiddenInput.value = optionSelecionada ? optionSelecionada.dataset.id : '';
}

document.getElementById('formPerfilUsuario').addEventListener('submit', function (e) {
    const novaSenha = document.getElementById('novaSenha').value;
    const confirmarSenha = document.getElementById('confirmarSenha').value;

    if (novaSenha || confirmarSenha) {
        if (novaSenha === confirmarSenha) {
            alert('Senha será atualizada ao salvar o formulário.');
        } else {
            alert('As senhas não coincidem. A senha não será atualizada.');
        }
    }
});
