document.addEventListener("DOMContentLoaded", () => {
    const textarea   = document.getElementById("news_text");
    const charCount  = document.getElementById("char-count");
    const form       = document.getElementById("analyze-form");
    const submitBtn  = document.getElementById("analyze-btn");
    const btnSpinner = document.getElementById("btn-spinner");
    const btnText    = document.getElementById("btn-text");
    const clearBtn   = document.getElementById("clear-btn");
    const resultCard = document.getElementById("result-card");
    const errorAlert = document.getElementById("error-alert");

    // Auto-focus textarea on load
    if (textarea) {
        textarea.focus();
    }

    // Live character counter
    const updateCount = () => {
        if (!textarea || !charCount) return;
        const len = textarea.value.length;
        charCount.textContent = `${len.toLocaleString()} characters`;
    };

    if (textarea && charCount) {
        textarea.addEventListener("input", updateCount);
        updateCount();
    }

    // Loading state on submit
    if (form && submitBtn && btnSpinner && btnText) {
        form.addEventListener("submit", () => {
            submitBtn.disabled = true;
            btnSpinner.classList.remove("d-none");
            btnText.textContent = "Analyzing...";
        });
    }

    // CLEAR BUTTON: clear textarea, reset counter, hide result & error
    if (clearBtn && textarea) {
        clearBtn.addEventListener("click", () => {
            textarea.value = "";
            textarea.focus();
            updateCount();

            // Hide result card if present
            if (resultCard) {
                resultCard.remove();
            }

            // Hide error alert if present
            if (errorAlert) {
                errorAlert.remove();
            }
        });
    }
});