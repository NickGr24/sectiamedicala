document.addEventListener("DOMContentLoaded", function () {
    const numeInput = document.getElementById("id_nume");
    if (!numeInput) return;

    const form = numeInput.closest("form");
    const prenume = form.querySelector("#id_prenume");
    const patronimicul = form.querySelector("#id_patronimicul");
    const grupa = form.querySelector("#id_grupa_academica");
    const patientId = form.querySelector("#id_patient_id");

    // Create dropdown
    const dropdown = document.createElement("div");
    dropdown.className = "autocomplete-dropdown";
    numeInput.parentNode.style.position = "relative";
    numeInput.parentNode.appendChild(dropdown);

    let debounceTimer;

    numeInput.addEventListener("input", function () {
        clearTimeout(debounceTimer);
        const q = this.value.trim();
        if (q.length < 2) {
            dropdown.style.display = "none";
            return;
        }
        debounceTimer = setTimeout(() => fetchSuggestions(q), 250);
    });

    async function fetchSuggestions(q) {
        try {
            const resp = await fetch(`/api/patients/autocomplete/?q=${encodeURIComponent(q)}`);
            const data = await resp.json();

            dropdown.innerHTML = "";
            if (data.length === 0) {
                dropdown.style.display = "none";
                return;
            }

            data.forEach(patient => {
                const item = document.createElement("div");
                item.className = "autocomplete-item";
                item.textContent = patient.display +
                    (patient.grupa_academica ? ` — ${patient.grupa_academica}` : "");

                item.addEventListener("click", () => selectPatient(patient));
                dropdown.appendChild(item);
            });
            dropdown.style.display = "block";
        } catch (e) {
            dropdown.style.display = "none";
        }
    }

    function selectPatient(p) {
        numeInput.value = p.nume;
        if (prenume) prenume.value = p.prenume;
        if (patronimicul) patronimicul.value = p.patronimicul;
        if (grupa) grupa.value = p.grupa_academica;
        if (patientId) patientId.value = p.id;
        dropdown.style.display = "none";
        // Focus next field after selection for fast data entry
        const adresare = form.querySelector("#id_adresare");
        if (adresare) adresare.focus();
    }

    // Close dropdown on outside click
    document.addEventListener("click", function (e) {
        if (!numeInput.contains(e.target) && !dropdown.contains(e.target)) {
            dropdown.style.display = "none";
        }
    });

    // Keyboard navigation
    numeInput.addEventListener("keydown", function (e) {
        const items = dropdown.querySelectorAll(".autocomplete-item");
        if (!items.length || dropdown.style.display === "none") return;

        const active = dropdown.querySelector(".autocomplete-item.active");
        let idx = Array.from(items).indexOf(active);

        if (e.key === "ArrowDown") {
            e.preventDefault();
            if (active) active.classList.remove("active");
            idx = (idx + 1) % items.length;
            items[idx].classList.add("active");
            items[idx].scrollIntoView({ block: "nearest" });
        } else if (e.key === "ArrowUp") {
            e.preventDefault();
            if (active) active.classList.remove("active");
            idx = idx <= 0 ? items.length - 1 : idx - 1;
            items[idx].classList.add("active");
            items[idx].scrollIntoView({ block: "nearest" });
        } else if (e.key === "Enter" && active) {
            e.preventDefault();
            active.click();
        } else if (e.key === "Escape") {
            dropdown.style.display = "none";
        }
    });
});
