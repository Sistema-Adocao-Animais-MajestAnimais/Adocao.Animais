
document.addEventListener("DOMContentLoaded", () => {

    const form = document.getElementById("cadastro-ong-form");

    if (!form) return;

    // Campos do formulário
    const cnpj = document.getElementById("cnpj");
    const cnpjErro = document.getElementById("cnpj-erro");

    const descricao = document.getElementById("descricao");
    const contagem = document.getElementById("descricao-contagem");

    const mensagem = document.getElementById("cadastro-ong-erro");
    const botao = document.getElementById("cadastro-ong-submit");


    // =====================================
    // FORMATAÇÃO DO CNPJ
    // =====================================

    cnpj.addEventListener("input", () => {

        let valor = cnpj.value.replace(/\D/g, "").slice(0, 14);

        valor = valor
            .replace(/^(\d{2})(\d)/, "$1.$2")
            .replace(/^(\d{2})\.(\d{3})(\d)/, "$1.$2.$3")
            .replace(/\.(\d{3})(\d)/, ".$1/$2")
            .replace(/(\d{4})(\d)/, "$1-$2");

        cnpj.value = valor;

        if (cnpjErro) {
            cnpjErro.textContent = "";
        }

        mensagem.textContent = "";

    });


    // =====================================
    // CONTADOR DA DESCRIÇÃO
    // =====================================

    function atualizarContagem() {

        contagem.textContent = descricao.value.length;

    }

    descricao.addEventListener("input", () => {

        atualizarContagem();
        mensagem.textContent = "";

    });

    atualizarContagem();


    // =====================================
    // ENVIO DO FORMULÁRIO
    // =====================================

    form.addEventListener("submit", () => {

        botao.disabled = true;

        botao.textContent = "Enviando...";

    });

});
