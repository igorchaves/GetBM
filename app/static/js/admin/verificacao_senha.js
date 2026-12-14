// GETBM2-LEGACY-REVIEW
// Status: Pendente
// Escopo: Feedback visual de requisitos de senha.
//
// Regra historica identificada:
// - pelo menos uma letra maiuscula;
// - pelo menos uma letra minuscula;
// - pelo menos um numero;
// - pelo menos um caractere especial;
// - minimo de 8 caracteres;
// - senha e confirmacao devem coincidir.
//
// Motivo da revisao:
// - a regra pertence ao legado e precisa ser validada antes do GetBM 2.0;
// - validacao no frontend serve apenas como feedback de experiencia;
// - politica definitiva de senha deve ser aplicada pelo backend;
// - autenticacao real esta fora do Incremento 01.
//
// Direcao 2.0:
// - avaliar a politica de senha antes da autenticacao produtiva;
// - se aprovada, implementar feedback equivalente no React;
// - utilizar Form/validacoes do Ant Design quando aplicavel;
// - manter a validacao definitiva no backend;
// - nao tratar este JavaScript como fonte oficial da politica de senha.
//
// Acao atual: preservar como regra historica para futura validacao.S

document.addEventListener('DOMContentLoaded', function () {
    const novaSenha = document.getElementById('novaSenha');
    const confirmarSenha = document.getElementById('confirmarSenha');

    const criterios = {
        maiuscula: { regex: /[A-Z]/, elemento: 'criterio-maiuscula' },
        minuscula: { regex: /[a-z]/, elemento: 'criterio-minuscula' },
        numero: { regex: /[0-9]/, elemento: 'criterio-numero' },
        especial: { regex: /[^A-Za-z0-9]/, elemento: 'criterio-especial' },
        comprimento: { regex: /.{8,}/, elemento: 'criterio-comprimento' }
    };

    function atualizarStatus(id, valido) {
        const el = document.getElementById(id);
        el.classList.remove('valido', 'invalido');
        el.classList.add(valido ? 'valido' : 'invalido');
    }

    function verificarSenha() {
        const senha = novaSenha.value;
        const confirmacao = confirmarSenha.value;

        for (const chave in criterios) {
            const { regex, elemento } = criterios[chave];
            atualizarStatus(elemento, regex.test(senha));
        }

        const iguais = senha && confirmacao && senha === confirmacao;
        atualizarStatus('criterio-igualdade', iguais);
    }

    novaSenha.addEventListener('input', verificarSenha);
    confirmarSenha.addEventListener('input', verificarSenha);
});
