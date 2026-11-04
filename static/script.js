javascript
// ========================================
// CHAMA SESI - SCRIPT PRINCIPAL
// ========================================

// Quando a página terminar de carregar
document.addEventListener("DOMContentLoaded", function () {

    console.log("CHAMA SESI carregado com sucesso!");


    // ========================================
    // PESQUISA NAS TABELAS
    // ========================================

    const camposPesquisa = document.querySelectorAll(
        ".search-area input"
    );

    camposPesquisa.forEach(function (campo) {

        campo.addEventListener("input", function () {

            const textoPesquisa = campo.value.toLowerCase();

            const contentBox = campo.closest(".content-box");

            if (!contentBox) {
                return;
            }

            const tabela = contentBox.querySelector("tbody");

            if (!tabela) {
                return;
            }

            const linhas = tabela.querySelectorAll("tr");

            linhas.forEach(function (linha) {

                const textoLinha = linha.textContent.toLowerCase();

                if (textoLinha.includes(textoPesquisa)) {
                    linha.style.display = "";
                } else {
                    linha.style.display = "none";
                }

            });

        });

    });


    // ========================================
    // FILTRO DE STATUS
    // ========================================

    const filtrosStatus = document.querySelectorAll(
        ".search-area select"
    );

    filtrosStatus.forEach(function (filtro) {

        filtro.addEventListener("change", function () {

            const valor = filtro.value.toLowerCase();

            const contentBox = filtro.closest(".content-box");

            if (!contentBox) {
                return;
            }

            const tabela = contentBox.querySelector("tbody");

            if (!tabela) {
                return;
            }

            const linhas = tabela.querySelectorAll("tr");

            linhas.forEach(function (linha) {

                if (valor === "") {
                    linha.style.display = "";
                    return;
                }

                const textoLinha = linha.textContent.toLowerCase();

                if (textoLinha.includes(valor)) {
                    linha.style.display = "";
                } else {
                    linha.style.display = "none";
                }

            });

        });

    });


    // ========================================
    // FORMULÁRIOS
    // ========================================

    // Os formulários agora são enviados
    // normalmente para o Flask.

    console.log("Formulários conectados ao Flask.");

});
