document.addEventListener("DOMContentLoaded", function () {

    // ================================
    // FORM SUBMIT ANIMATION
    // ================================

    const form = document.querySelector("form");
    const button = document.querySelector(".predict-btn");

    if (form && button) {

        form.addEventListener("submit", function () {

            button.disabled = true;

            button.innerHTML = `
                <span class="spinner-border spinner-border-sm"
                      role="status"
                      aria-hidden="true"></span>
                Analyzing Customer...
            `;

        });

    }


    // ================================
    // INPUT HOVER / FOCUS EFFECT
    // ================================

    const inputs = document.querySelectorAll(
        ".form-control, .form-select"
    );

    inputs.forEach(function (input) {

        input.addEventListener("focus", function () {
            this.parentElement.classList.add("input-active");
        });

        input.addEventListener("blur", function () {
            this.parentElement.classList.remove("input-active");
        });

    });


    // ================================
    // NUMBER INPUT VALIDATION
    // ================================

    const numberInputs = document.querySelectorAll(
        'input[type="number"]'
    );

    numberInputs.forEach(function (input) {

        input.addEventListener("input", function () {

            if (this.value < 0) {
                this.value = 0;
            }

        });

    });


    // ================================
    // PREDICTION RESULT ANIMATION
    // ================================

    const result = document.querySelector(".prediction-card");

    if (result) {

        result.style.opacity = "0";
        result.style.transform = "translateY(15px)";

        setTimeout(function () {

            result.style.transition =
                "all 0.5s ease";

            result.style.opacity = "1";
            result.style.transform =
                "translateY(0)";

        }, 100);

    }

});