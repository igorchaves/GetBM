// GETBM2-LEGACY-REVIEW
// Status: Pendente
// Escopo: Cadastro e validacao legada de Usuario.
//
// Conceitos potencialmente preservaveis:
// - verificar duplicidade de identificacao do Usuario;
// - apresentar erro recuperavel;
// - limpar formulario e mensagens ao cancelar;
// - evitar persistencia quando a validacao falha.
//
// Motivo da revisao:
// - a interface sera reconstruida em React + TypeScript + Ant Design;
// - a validacao definitiva de unicidade deve ocorrer no backend/banco;
// - o legado faz uma chamada previa e depois uma segunda submissao;
// - administracao completa de Usuarios nao pertence ao Incremento 01.
//
// Direcao 2.0:
// - reconstruir formulario com Ant Design Form;
// - garantir unicidade definitivamente no backend e PostgreSQL;
// - evitar fluxo verificar-depois-salvar quando uma unica operacao
//   transacional puder retornar conflito;
// - tratar conflitos de identificacao por resposta padronizada da API;
// - controlar reset, loading, sucesso e erro pelo estado React;
// - revisar campos de Usuario conforme a especificacao futura;
// - aplicar politica de autorizacao administrativa quando definida.
//
// Pendencia relacionada: L07.
// Acao atual: preservar a intencao funcional;
// nao reutilizar diretamente a implementacao.

document.getElementById('formUsuario').addEventListener('submit', async function (e) {
    e.preventDefault();

    const codigo = document.getElementById('codigoUsuario').value;
    const mensagem = document.getElementById('mensagemUsuario');

    // Limpa mensagem anterior
    mensagem.textContent = '';
    mensagem.classList.remove('mostrar', 'erro', 'alert');

    try {
        const resposta = await fetch('/verificar-usuario', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ codigoUsuario: codigo })
        });

        const resultado = await resposta.json();
        console.log(resultado);

        if (resultado.existe) {
            mensagem.textContent = resultado.mensagem;
            mensagem.classList.add('alert', 'erro', 'mostrar');
            return;
        }

        this.submit();

    } catch (erro) {
        console.error('Erro ao verificar usuário:', erro);
        mensagem.textContent = 'Erro ao verificar usuário. Tente novamente.';
        mensagem.classList.add('alert', 'erro', 'mostrar');
    }
});


// ✅ Função para limpar o formulário e a mensagem
function limparFormularioUsuario() {
  const form = document.getElementById('formUsuario');
  const mensagem = document.getElementById('mensagemUsuario');

  form.reset(); // limpa os campos
  mensagem.textContent = '';
  mensagem.classList.remove('mostrar', 'erro', 'alert');
}

// Botão "Cancelar"
const btnCancelar = document.querySelector('.modal-btn-cancelar');
if (btnCancelar) {
  btnCancelar.addEventListener('click', () => {
    limparFormularioUsuario();
    document.getElementById('modalUsuario').style.display = 'none';
  });
}

// Botão "Fechar (X)"
const btnFechar = document.querySelector('.close');
if (btnFechar) {
  btnFechar.addEventListener('click', () => {
    limparFormularioUsuario();
    document.getElementById('modalUsuario').style.display = 'none';
  });
}
