// GETBM2-LEGACY-REVIEW
// Status: Pendente
// Escopo: Home e verificacao de sessao no frontend legado.
//
// Conceito potencialmente preservavel:
// - autenticacao e autorizacao devem ser validadas pelo backend;
// - o frontend nao deve ser a fonte definitiva de protecao de acesso.
//
// Motivo da revisao:
// - a rota /home e a interface Flask serao substituidas pelo App Shell React;
// - o GetBM 2.0 possui Projeto ativo, Projeto padrao e Projetos permitidos;
// - a estrategia definitiva de cookie/token ainda sera revisada;
// - o frontend precisara tratar respostas 401/403 e contexto invalido.
//
// Direcao 2.0:
// - nao reproduzir verificacao de autenticacao baseada somente no frontend;
// - centralizar consumo das APIs e tratamento de erros de acesso no React;
// - carregar o contexto de desenvolvimento no Incremento 01;
// - posteriormente integrar autenticacao real sem acoplar componentes
//   diretamente ao mecanismo de token;
// - substituir /home pela navegacao do App Shell e Visao Geral.
//
// Pendencia relacionada: L07.
// Acao atual: preservar apenas como referencia historica;
// nao reutilizar diretamente.

// A verificação do token no sessionStorage foi removida
// O cookie com o token será enviado automaticamente pelo navegador

/*fetch('/api/dados-home')
  .then(res => {
    if (!res.ok) {
      throw new Error('Falha ao carregar dados');
    }
    return res.json();
  })
  .then(data => {
    // renderiza dados na tela
    console.log('Dados recebidos:', data);
  })
  .catch(err => {
    console.error('Erro ao carregar dados:', err);
    window.location.href = '/auth/login';
  });
*/


  // Nenhuma verificação de token é necessária aqui
// O backend já protege a rota /home com @login_requerido

// Se quiser adicionar interações JS, pode fazer aqui
console.log('Página /home carregada com sucesso');
