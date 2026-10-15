/* ==========================================================
   SkinMatch — Recommendation Script
========================================================== */

document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("recommendationForm");
    const radioInputs = document.querySelectorAll('input[name="skin_type"]');
    const checkboxInputs = document.querySelectorAll('input[name="skin_concern[]"]');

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

    // Form submission validation
    if (form) {
        form.addEventListener("submit", (e) => {
            const hasSkinType = document.querySelector('input[name="skin_type"]:checked');
            const hasConcern = document.querySelector('input[name="skin_concern[]"]:checked');

            if (!hasSkinType) {
                e.preventDefault();
                alert("Please select your skin type in Step 1.");
                const step1 = document.querySelector(".recommendation-card");
                if (step1) step1.scrollIntoView({ behavior: "smooth" });
                return false;
            }

            if (!hasConcern) {
                e.preventDefault();
                alert("Please select at least one skin concern in Step 2.");
                const step2 = document.querySelectorAll(".recommendation-card")[1];
                if (step2) step2.scrollIntoView({ behavior: "smooth" });
                return false;
            }

            // Disable submit button & show loading state
            const btn = document.getElementById("submitBtn");
            if (btn) {
                btn.disabled = true;
                btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> <span>Analyzing & Matching...</span>';
            }
        });
    }
});