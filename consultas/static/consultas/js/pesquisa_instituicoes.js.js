document.addEventListener("DOMContentLoaded", function () {
    const searchInput = document.getElementById("ngo-search");
    const clearButton = document.getElementById("ngo-clear");
    const resultsContainer = document.getElementById("ngo-results");
    const resultsCount = document.getElementById("ngo-count");
    const emptyMessage = document.getElementById("ngo-empty");

    // Verifica se os elementos necessários existem na página.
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
        resultsContainer.querySelectorAll(".ngo-card")
    );

    // Normaliza o texto para facilitar a pesquisa.
    function normalizeText(text) {
        return text
            .toLocaleLowerCase("pt-BR")
            .normalize("NFD")
            .replace(/[\u0300-\u036f]/g, "")
            .trim();
    }

    // Atualiza a quantidade de resultados.
    function updateCount(quantity) {
        const label = quantity === 1 ? "resultado" : "resultados";
        resultsCount.textContent = `${quantity} ${label}`;
    }

    // Controla a visibilidade do botão de limpar.
    function updateClearButton() {
        clearButton.hidden = searchInput.value.length === 0;
    }

    // Filtra as instituições já carregadas na página.
    function filterInstitutions() {
        const searchTerm = normalizeText(searchInput.value);
        let visibleCount = 0;

        cards.forEach(function (card) {
            const cardText = normalizeText(card.textContent);
            const matches = cardText.includes(searchTerm);

            card.hidden = !matches;

            if (matches) {
                visibleCount++;
            }
        });

        updateCount(visibleCount);

        // A mensagem aparece somente quando existem cards,
        // mas nenhum corresponde à pesquisa digitada.
        emptyMessage.hidden =
            cards.length === 0 || visibleCount > 0;

        updateClearButton();
    }

    // Pesquisa enquanto a pessoa digita.
    searchInput.addEventListener("input", filterInstitutions);

    // Limpa o campo e envia o formulário para remover
    // também o filtro aplicado pelo servidor.
    clearButton.addEventListener("click", function () {
        searchInput.value = "";

        if (searchForm) {
            searchForm.requestSubmit();
        }
    });

    // Configuração inicial.
    filterInstitutions();
});