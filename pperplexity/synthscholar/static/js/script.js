class SynthScholar {
    constructor() {
        this.initializeEventListeners();
    }

    initializeEventListeners() {
        const form = document.getElementById('researchForm');
        const newResearchBtn = document.getElementById('newResearchBtn');
        const retryBtn = document.getElementById('retryBtn');

        form.addEventListener('submit', (e) => this.handleSubmit(e));
        if (newResearchBtn) {
            newResearchBtn.addEventListener('click', () => this.resetForm());
        }
        if (retryBtn) {
            retryBtn.addEventListener('click', () => this.resetForm());
        }
    }

    async handleSubmit(e) {
        e.preventDefault();
        
        const topic = document.getElementById('topic').value.trim();
        if (!topic) {
            this.showError('Please enter a research topic.');
            return;
        }

        this.showLoading(true);
        this.hideResults();
        this.hideError();

        try {
            const response = await fetch('/research', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ topic })
            });

            const data = await response.json();

            if (response.ok && data.success) {
                this.showResults(data);
            } else {
                this.showError(data.error || 'An unexpected error occurred.');
            }
        } catch (error) {
            console.error('Error:', error);
            this.showError('Network error. Please check your connection and try again.');
        } finally {
            this.showLoading(false);
        }
    }

    showLoading(show) {
        const btn = document.getElementById('generateBtn');
        const btnText = btn.querySelector('.btn-text');
        const btnLoading = btn.querySelector('.btn-loading');

        if (show) {
            btn.disabled = true;
            btnText.style.display = 'none';
            btnLoading.style.display = 'flex';
        } else {
            btn.disabled = false;
            btnText.style.display = 'block';
            btnLoading.style.display = 'none';
        }
    }

    showResults(data) {
        const resultDiv = document.getElementById('result');
        const audioPlayer = document.getElementById('audioPlayer');
        const scriptPreview = document.getElementById('scriptPreview');
        const downloadBtn = document.getElementById('downloadBtn');

        // Set audio source
        audioPlayer.src = data.audio_url;
        
        // Set script preview
        scriptPreview.textContent = data.script_preview;
        
        // Set download link
        downloadBtn.href = data.audio_url;
        downloadBtn.download = `synthscholar_${data.topic.replace(/[^a-z0-9]/gi, '_').toLowerCase()}.mp3`;

        resultDiv.style.display = 'block';
        resultDiv.scrollIntoView({ behavior: 'smooth' });
    }

    showError(message) {
        const errorDiv = document.getElementById('error');
        const errorMessage = document.getElementById('errorMessage');

        errorMessage.textContent = message;
        errorDiv.style.display = 'block';
        errorDiv.scrollIntoView({ behavior: 'smooth' });
    }

    hideResults() {
        const resultDiv = document.getElementById('result');
        resultDiv.style.display = 'none';
    }

    hideError() {
        const errorDiv = document.getElementById('error');
        errorDiv.style.display = 'none';
    }

    resetForm() {
        document.getElementById('researchForm').reset();
        this.hideResults();
        this.hideError();
        document.getElementById('topic').focus();
    }
}

// Initialize the application when the DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new SynthScholar();
});

// Add some interactive features
document.addEventListener('DOMContentLoaded', () => {
    const textarea = document.getElementById('topic');
    
    // Auto-resize textarea
    textarea.addEventListener('input', function() {
        this.style.height = 'auto';
        this.style.height = (this.scrollHeight) + 'px';
    });

    // Add some example topics for inspiration
    const examples = [
        "The ethical implications of gene editing technologies like CRISPR",
        "Renewable energy adoption in developing countries",
        "The impact of social media on mental health",
        "Space exploration and colonization prospects",
        "Artificial intelligence in healthcare diagnostics"
    ];

    // Cycle through examples in placeholder (optional enhancement)
    let exampleIndex = 0;
    setInterval(() => {
        textarea.placeholder = `e.g., '${examples[exampleIndex]}'`;
        exampleIndex = (exampleIndex + 1) % examples.length;
    }, 3000);
});