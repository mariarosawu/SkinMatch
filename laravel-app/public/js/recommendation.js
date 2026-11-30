/* ==========================================================
   SkinMatch — Recommendation Script
========================================================== */

document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("recommendationForm");
    const radioInputs = document.querySelectorAll('input[name="skin_type"]');
    const checkboxInputs = document.querySelectorAll('input[name="skin_concern[]"]');

    // Validation notification elements (defined in recommendation.blade.php)
    const alertBox = document.getElementById("formValidationAlert");
    const alertList = document.getElementById("formValidationList");
    const typeCard = document.getElementById("skinTypeCard");
    const concernCard = document.getElementById("skinConcernCard");
    const typeError = document.getElementById("skinTypeError");
    const concernError = document.getElementById("skinConcernError");

    const MSG_TYPE = "Select your skin type.";
    const MSG_CONCERN = "Select at least one skin concern.";

    // Sync card 'selected' class based on input checked status
    function syncCardState(input) {
        const card = input.closest(".option-card");
        if (!card) return;

        if (input.type === "radio") {
            // For radio, unselect all other cards in same group
            radioInputs.forEach(r => {
                const c = r.closest(".option-card");
                if (c) c.classList.remove("selected");
            });
            if (input.checked) {
                card.classList.add("selected");
            }
        } else if (input.type === "checkbox") {
            card.classList.toggle("selected", input.checked);
        }
    }

    // Attach native change listeners
    radioInputs.forEach(input => {
        input.addEventListener("change", () => syncCardState(input));
    });

    checkboxInputs.forEach(input => {
        input.addEventListener("change", () => syncCardState(input));
    });

    // ------------------------------------------------------
    // Validation notifications
    // ------------------------------------------------------
    const hasSkinType = () =>
        document.querySelector('input[name="skin_type"]:checked') !== null;

    const hasConcern = () =>
        document.querySelector('input[name="skin_concern[]"]:checked') !== null;

    function setError(card, errorEl, show) {
        if (card) card.classList.toggle("has-error", show);
        if (errorEl) errorEl.hidden = !show;
    }

    function renderAlert(messages) {
        if (!alertBox || !alertList) return;

        alertList.innerHTML = "";
        messages.forEach(text => {
            const li = document.createElement("li");
            li.textContent = text;
            alertList.appendChild(li);
        });

        alertBox.hidden = messages.length === 0;
    }

    if (form) {
        // Form submission validation
        form.addEventListener("submit", (e) => {
            const typeOk = hasSkinType();
            const concernOk = hasConcern();

            setError(typeCard, typeError, !typeOk);
            setError(concernCard, concernError, !concernOk);

            if (!typeOk || !concernOk) {
                e.preventDefault();

                const messages = [];
                if (!typeOk) messages.push(MSG_TYPE);
                if (!concernOk) messages.push(MSG_CONCERN);
                renderAlert(messages);

                // Scroll to the first section that still needs an answer.
                const firstMissing = !typeOk ? typeCard : concernCard;
                if (firstMissing) {
                    firstMissing.scrollIntoView({ behavior: "smooth", block: "center" });
                }
                if (alertBox) alertBox.focus({ preventScroll: true });

                return false;
            }

            renderAlert([]);

            // Disable submit button & show loading state
            const btn = document.getElementById("submitBtn");
            if (btn) {
                btn.disabled = true;
                btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> <span>Analyzing & Matching...</span>';
            }
        });

        // Clear each warning as soon as the user fixes it.
        form.addEventListener("change", () => {
            const messages = [];

            if (hasSkinType()) {
                setError(typeCard, typeError, false);
            } else if (typeError && !typeError.hidden) {
                messages.push(MSG_TYPE);
            }

            if (hasConcern()) {
                setError(concernCard, concernError, false);
            } else if (concernError && !concernError.hidden) {
                messages.push(MSG_CONCERN);
            }

            renderAlert(messages);
        });
    }

    // After a server-side validation redirect the alert is already visible:
    // bring it into view instead of leaving the page at the top.
    if (alertBox && !alertBox.hidden) {
        alertBox.scrollIntoView({ behavior: "smooth", block: "center" });
    }
});