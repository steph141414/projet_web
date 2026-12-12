document.addEventListener('DOMContentLoaded', function () {
    const inputFichier = document.querySelector('#form_image input[type="file"]');
    const texteFichier = document.getElementById('nom-fichier');
    const previewContainer = document.getElementById('preview-container');

    if (!inputFichier || !texteFichier) return;

    const texteAucunFichier = texteFichier.dataset.defaultText || texteFichier.textContent;

    inputFichier.addEventListener('change', function () {
        if (previewContainer) {
            previewContainer.innerHTML = '';
        }

        if (this.files && this.files.length > 0) {
            if (this.files.length === 1) {
                texteFichier.textContent = this.files[0].name;
            } else {
                texteFichier.textContent = `${this.files.length} images sélectionnées`;
            }

            if (previewContainer) {
                Array.from(this.files).forEach(function (fichier) {
                    const img = document.createElement('img');
                    img.src = URL.createObjectURL(fichier);
                    img.alt = fichier.name;
                    img.className = 'image-preview-item';
                    previewContainer.appendChild(img);
                });
            }
        } else {
            texteFichier.textContent = texteAucunFichier;
        }
    });
});