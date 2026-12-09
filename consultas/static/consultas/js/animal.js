
document.addEventListener("DOMContentLoaded", () => {
    const mainImage = document.getElementById("main-animal-image");

    // Verifica se a imagem do animal existe na página.
    if (!mainImage) {
        return;
    }

    // Exibe a imagem alternativa caso ocorra uma falha no carregamento.
    mainImage.addEventListener("error", () => {
        const placeholderUrl = "/static/core/img/pet-placeholder.png";

        // Evita tentativas repetidas caso a imagem alternativa também falhe.
        if (mainImage.dataset.fallbackApplied === "true") {
            return;
        }

        mainImage.dataset.fallbackApplied = "true";
        mainImage.src = placeholderUrl;
        mainImage.alt = "Imagem do animal não disponível";
    });
});