// GETBM2-LEGACY-REVIEW
// Status: Pendente
// Escopo: Interface e regras legadas de parametrizacao de Sprint.
//
// Conceitos potencialmente preservaveis:
// - validacao visual de campos obrigatorios;
// - referencia de data minima no cadastro;
// - feedback de estado vazio e erro;
// - atualizacao da lista apos persistencia;
// - exibicao de data inicial e final;
// - comunicacao com API JSON.
//
// Regra de negocio ja confirmada:
// - dias uteis consideram segunda a sexta-feira.
//
// Pontos obrigatorios de revisao:
// - Sprint passa a pertencer obrigatoriamente ao Projeto;
// - revisar significado e unidade de duracao;
// - revisar forma de definicao/calculo da data final;
// - validar sobreposicao com outras Sprints do mesmo Projeto;
// - definir situacao e ciclo da Sprint;
// - diferenciar inativacao, cancelamento, inicio e encerramento;
// - alteracao de Sprint iniciada exige tratamento excepcional;
// - Sprint encerrada nao deve permitir alteracao comum de datas;
// - Sprint e Planejamento da US em Sprint permanecem separados;
// - avaliar regra de data minima para cenarios de cadastro e edicao.
//
// Direcao 2.0:
// - reconstruir com React + TypeScript + Ant Design;
// - utilizar DatePicker/Form/Table e componentes de feedback;
// - manter validacoes de experiencia no frontend;
// - executar validacoes definitivas de periodo no Flask;
// - registrar eventos relevantes no Historico;
// - substituir exclusao visual pela operacao de negocio apropriada;
// - padronizar loading, empty, error e success.
//
// Pendencias relacionadas: L01 e L06.
// Acao atual: preservar regras historicas uteis;
// detalhar o ciclo antes da nova implementacao.

document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('form-sprint');
  const tabela = document.getElementById('tabela-sprints');
  const campoDataInicio = document.getElementById('data_inicio');

  // Define apenas o mínimo como hoje, mas não preenche o valor
  const hoje = new Date().toISOString().split('T')[0];
  campoDataInicio.setAttribute('min', hoje);

  carregarTabela();

  form.addEventListener('submit', async (e) => {
    e.preventDefault();

    const sprint = document.getElementById('sprint').value.trim();
    const data_inicio = campoDataInicio.value;
    const duracao = document.getElementById('duracao').value;

    if (!sprint || !data_inicio || !duracao) {
      alert('Todos os campos são obrigatórios.');
      return;
    }

    try {
      const response = await fetch('/api/sprints', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ sprint, data_inicio, duracao })
      });

      const result = await response.json();
      if (response.ok) {
        form.reset();
        campoDataInicio.setAttribute('min', hoje); // Reaplica restrição após reset
        carregarTabela();
      } else {
        alert(result.error || 'Erro ao cadastrar sprint.');
      }
    } catch (error) {
      alert('Erro de conexão com o servidor.');
    }
  });

  async function carregarTabela() {
    try {
      const response = await fetch('/api/sprints');
      const sprints = await response.json();

      tabela.innerHTML = '';

      if (sprints.length === 0) {
        tabela.innerHTML = '<tr><td colspan="4" class="text-center">Nenhuma sprint cadastrada.</td></tr>';
        return;
      }

      sprints.forEach(sprint => {
        const tr = document.createElement('tr');
        tr.innerHTML = `
          <td>${sprint.nome}</td>
          <td>${formatarData(sprint.data_inicio)}</td>
          <td>${formatarData(sprint.data_fim)}</td>
          <td>
            <form onsubmit="return excluirSprint(${sprint.id});" style="display:inline;">
              <button type="submit" class="btn-icon-only">
                <i class="fas fa-trash-alt btn-remover"></i>
              </button>
            </form>
          </td>
        `;
        tabela.appendChild(tr);
      });
    } catch (error) {
      tabela.innerHTML = '<tr><td colspan="4" class="text-center">Erro ao carregar sprints.</td></tr>';
    }
  }

  window.excluirSprint = async function(id) {
    if (!confirm('Deseja realmente excluir esta sprint?')) return false;

    try {
      const response = await fetch(`/api/sprints/${id}`, { method: 'DELETE' });
      const result = await response.json();
      if (response.ok) {
        carregarTabela();
      } else {
        alert(result.error || 'Erro ao excluir sprint.');
      }
    } catch (error) {
      alert('Erro de conexão com o servidor.');
    }

    return false;
  }

  function formatarData(dataISO) {
    const [ano, mes, dia] = dataISO.split('-');
    return `${dia}/${mes}/${ano}`;
  }
});
