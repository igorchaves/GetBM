// GETBM2-LEGACY-REVIEW
// Status: Pendente
// Escopo: Fluxo frontend legado de autenticacao.
//
// Conceitos potencialmente preservaveis:
// - envio das credenciais ao backend via JSON;
// - autenticacao realizada pela API, nao pelo frontend;
// - tratamento separado de sucesso e falha;
// - token nao manipulado diretamente por este JavaScript.
//
// Motivo da revisao:
// - a interface de login sera reconstruida em React + TypeScript;
// - o redirecionamento direto para /home pertence ao frontend Flask legado;
// - apos login, o GetBM 2.0 deve resolver contexto,
//   Projetos permitidos e Projeto padrao antes da entrada operacional;
// - estrategia definitiva de cookie/token ainda deve ser validada;
// - mensagens e estados serao tratados pelo padrao do frontend React.
//
// Direcao 2.0:
// - reconstruir login com React + TypeScript + Ant Design;
// - consumir endpoint REST de autenticacao;
// - definir loading, erro, sucesso e indisponibilidade da API;
// - nao armazenar credenciais ou token de forma insegura no frontend;
// - apos autenticacao, carregar contexto do Usuario;
// - identificar Projetos permitidos;
// - validar Projeto padrao;
// - ativar o Projeto padrao quando valido;
// - direcionar para a Visao Geral do Projeto ativo;
// - tratar Usuario sem Projeto e Projeto padrao invalido;
// - revisar cookie, Bearer, CORS e CSRF junto da arquitetura de autenticacao.
//
// Pendencia relacionada: L07.
// Acao atual: preservar como referencia do fluxo;
// nao reutilizar diretamente no frontend React.

document.getElementById('login-form').addEventListener('submit', async function (e) {
    e.preventDefault();

    const usuario = this.usuario.value;
    const senha = this.senha.value;

    try {
        const response = await fetch('/auth/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ usuario, senha })
        });

        const data = await response.json();

        if (response.ok) {
            // O token já está no cookie, redireciona para a rota protegida
            window.location.href = '/home';
        } else {
            alert(data.erro || 'Erro ao fazer login');
        }
    } catch (error) {
        console.error('Erro na requisição:', error);
        alert('Erro ao conectar com o servidor.');
    }
});
