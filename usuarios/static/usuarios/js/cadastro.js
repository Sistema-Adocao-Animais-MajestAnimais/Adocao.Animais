
document.addEventListener("DOMContentLoaded", () => {
    const cpf = document.getElementById("cpf");

    // Mostrar e ocultar senhas.
    document.querySelectorAll(".cadastro-ver-senha").forEach((button) => {
        button.addEventListener("click", () => {
            const input = document.getElementById(
                button.dataset.password
            );

            if (!input) return;

            const mostrar = input.type === "password";
            input.type = mostrar ? "text" : "password";

            button.setAttribute(
                "aria-pressed",
                String(mostrar)
            );

            button.setAttribute(
                "aria-label",
                mostrar ? "Ocultar senha" : "Mostrar senha"
            );
        });
    });

    // Formatar CPF: 000.000.000-00.
    if (cpf) {
        cpf.addEventListener("input", () => {
            let valor = cpf.value.replace(/\D/g, "").slice(0, 11);

            valor = valor
                .replace(/^(\d{3})(\d)/, "$1.$2")
                .replace(/^(\d{3})\.(\d{3})(\d)/, "$1.$2.$3")
                .replace(/\.(\d{3})(\d)/, ".$1-$2");

            cpf.value = valor;
        });
    }
});
