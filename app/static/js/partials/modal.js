// GETBM2-REFACTOR
// Status: Pendente
// Escopo: Infraestrutura generica de modais do frontend legado.
//
// Conceito preservavel:
// - utilizar dialogos para operacoes contextuais e confirmacoes.
//
// Motivo:
// - abertura, fechamento e tamanho sao controlados manualmente pelo DOM;
// - React + Ant Design fornecerao componentes proprios para Modal,
//   Drawer e Popconfirm;
// - quantidade de campos nao deve definir automaticamente
//   o componente ou tamanho adequado.
//
// Direcao 2.0:
// - substituir por componentes Ant Design;
// - utilizar Drawer para formularios e detalhes quando definido pelo Figma;
// - utilizar Modal/Popconfirm para confirmacoes;
// - definir dimensoes pelo objetivo e densidade da interface;
// - tratar abertura, fechamento, loading e erros pelo estado React;
// - preservar foco, teclado e acessibilidade do componente do design system.
//
// Acao atual: preservar apenas como referencia visual;
// nao transportar a implementacao.

document.addEventListener("DOMContentLoaded", function () {
  const openButtons = document.querySelectorAll("[data-modal-target]");
  const closeButtons = document.querySelectorAll(".modal .close, .modal .btn-secondary");

  openButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const modalId = btn.getAttribute("data-modal-target");
      const modal = document.getElementById(modalId);
      if (modal) {
        modal.style.display = "block";
      } else {
        console.warn(`Modal com ID "${modalId}" não encontrado.`);
      }
    });
  });

  closeButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const modal = btn.closest(".modal");
      if (modal) {
        modal.style.display = "none";
      }
    });
  });

  window.addEventListener("click", (event) => {
    if (event.target.classList.contains("modal")) {
      event.target.style.display = "none";
    }
  });

    // Função de ajuste de largura
  function ajustarLarguraModal(modal) {
    const modalContent = modal.querySelector(".modal-content");
    const fieldCount = modal.querySelectorAll(".form-group").length;

    modalContent.classList.remove("modal-small", "modal-medium", "modal-large");

    if (fieldCount <= 2) {
      modalContent.classList.add("modal-small");
    } else if (fieldCount <= 6) {
      modalContent.classList.add("modal-medium");
    } else {
      modalContent.classList.add("modal-large");
    }
  }
});

