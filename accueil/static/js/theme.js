const bouton = document.getElementById("theme_toggle");

const themeEnregistre = localStorage.getItem("theme");

if (themeEnregistre === "nuit") {
    document.body.classList.add("nuit");
    bouton.textContent = "☀️";
} else {
    document.body.classList.remove("nuit");
    bouton.textContent = "🌙";
}

bouton.addEventListener("click", function() {

    document.body.classList.toggle("nuit");

    const modenuit = document.body.classList.contains("nuit");

    if (modenuit) {
        localStorage.setItem("theme", "nuit");
        bouton.textContent = "☀️";
    } else {
        localStorage.setItem("theme", "jour");
        bouton.textContent = "🌙";
    }
});


