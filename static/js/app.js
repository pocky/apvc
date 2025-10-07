const dropzone = document.getElementById('dropzone');
const fileInput = document.getElementById('fileInput');
const selectButton = document.getElementById('selectButton');
const progressSection = document.getElementById('progressSection');
const progressFill = document.getElementById('progressFill');
const progressText = document.getElementById('progressText');
const resultSection = document.getElementById('resultSection');
const errorSection = document.getElementById('errorSection');
const errorText = document.getElementById('errorText');
const downloadLink = document.getElementById('downloadLink');
const resultFilename = document.getElementById('resultFilename');
const convertAnother = document.getElementById('convertAnother');
const tryAgain = document.getElementById('tryAgain');
const durationInput = document.getElementById('duration');

selectButton.addEventListener('click', () => {
    fileInput.click();
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        handleFile(e.target.files[0]);
    }
});

dropzone.addEventListener('click', () => {
    fileInput.click();
});

dropzone.addEventListener('dragover', (e) => {
    e.preventDefault();
    e.stopPropagation();
    dropzone.classList.add('drag-over');
});

dropzone.addEventListener('dragleave', (e) => {
    e.preventDefault();
    e.stopPropagation();
    dropzone.classList.remove('drag-over');
});

dropzone.addEventListener('drop', (e) => {
    e.preventDefault();
    e.stopPropagation();
    dropzone.classList.remove('drag-over');

    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFile(files[0]);
    }
});

convertAnother.addEventListener('click', resetUI);
tryAgain.addEventListener('click', resetUI);

function handleFile(file) {
    if (!file.name.toLowerCase().endsWith('.pdf')) {
        showError('Please select a valid PDF file');
        return;
    }

    if (file.size > 50 * 1024 * 1024) {
        showError('File size exceeds 50MB limit');
        return;
    }

    uploadFile(file);
}

async function uploadFile(file) {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('duration', durationInput.value);

    hideAllSections();
    progressSection.style.display = 'block';
    progressFill.style.width = '0%';
    progressText.textContent = 'Uploading and processing...';

    // Simulate progress
    let progress = 0;
    const progressInterval = setInterval(() => {
        if (progress < 90) {
            progress += Math.random() * 10;
            progressFill.style.width = Math.min(progress, 90) + '%';
        }
    }, 500);

    try {
        const response = await fetch('/upload', {
            method: 'POST',
            body: formData
        });

        clearInterval(progressInterval);

        const data = await response.json();

        if (response.ok && data.success) {
            progressFill.style.width = '100%';
            progressText.textContent = 'Complete!';

            setTimeout(() => {
                showSuccess(data.filename, data.download_url);
            }, 500);
        } else {
            showError(data.error || 'An error occurred during conversion');
        }
    } catch (error) {
        clearInterval(progressInterval);
        showError('Network error. Please try again.');
    }
}

function showSuccess(filename, downloadUrl) {
    hideAllSections();
    resultSection.style.display = 'block';
    resultFilename.textContent = filename;
    downloadLink.href = downloadUrl;
}

function showError(message) {
    hideAllSections();
    errorSection.style.display = 'block';
    errorText.textContent = message;
}

function hideAllSections() {
    progressSection.style.display = 'none';
    resultSection.style.display = 'none';
    errorSection.style.display = 'none';
}

function resetUI() {
    hideAllSections();
    fileInput.value = '';
    progressFill.style.width = '0%';
}
