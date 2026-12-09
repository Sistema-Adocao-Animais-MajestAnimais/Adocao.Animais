document.addEventListener("DOMContentLoaded", function () {
    const searchInput = document.getElementById("pet-search");
    const clearButton = document.getElementById("pet-clear");
    const resultsContainer = document.getElementById("animals-results");
    const resultsCount = document.getElementById("animals-count");
    const emptyMessage = document.getElementById("animals-empty");

    // Verifica se os elementos necessários existem.
    if (
        !searchInput ||
        !clearButton ||
        !resultsContainer ||
        !resultsCount ||
        !emptyMessage
    ) {
        return;
    }

    const searchForm = searchInput.closest("form");

    const cards = Array.from(
        resultsContainer.querySelectorAll(".result-card")
    );

    // Remove acentos e padroniza o texto pesquisado.
    function normalizeText(text) {
        return (text || "")
            .toLocaleLowerCase("pt-BR")
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .trim();
    }

    // Atualiza a quantidade de animais encontrados.
    function updateCount(quantity) {
        const label = quantity === 1 ? "resultado" : "resultados";

        resultsCount.textContent = `${quantity} ${label}`;
    }

    // Controla a exibição do botão de limpar.
    function updateClearButton() {
        clearButton.hidden = searchInput.value.length === 0;
    }

    // Filtra os animais conforme o texto digitado.
    function filterAnimals() {
        const searchTerm = normalizeText(searchInput.value);

        let visibleCount = 0;

        cards.forEach(function (card) {
            const searchableContent = normalizeText(
                `${card.dataset.search || ""} ${card.textContent}`
            );

            const matches = searchableContent.includes(searchTerm);

            card.hidden = !matches;

            if (matches) {
                visibleCount++;
            }
        });

        updateCount(visibleCount);

        // Só mostra esta mensagem quando havia animais
        // carregados, mas nenhum corresponde à pesquisa.
        emptyMessage.hidden =
            cards.length === 0 || visibleCount > 0;

        updateClearButton();
    }

    // Pesquisa enquanto a pessoa digita.
    searchInput.addEventListener("input", filterAnimals);

    // Limpa a pesquisa e recarrega todos os resultados
    // disponíveis no banco de dados.
    clearButton.addEventListener("click", function () {
        searchInput.value = "";

        if (searchForm) {
            searchForm.requestSubmit();
        } else {
            filterAnimals();
            searchInput.focus();
        }
    });

    // Inicializa a página com os resultados atuais.
    filterAnimals();
});