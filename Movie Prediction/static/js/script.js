document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('predictionForm');
    const resultContainer = document.getElementById('resultContainer');
    const resultValue = document.getElementById('resultValue');
    const btnText = document.querySelector('.btn-text');
    const loader = document.querySelector('.loader');

    form.addEventListener('submit', async (e) => {
        e.preventDefault();

        // UI States
        btnText.style.display = 'none';
        loader.style.display = 'block';
        resultContainer.style.display = 'none';

        const formData = new FormData(form);
        const data = Object.fromEntries(formData.entries());

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(data),
            });

            const result = await response.json();

            if (result.success) {
                setTimeout(() => {
                    resultValue.textContent = result.prediction.toUpperCase();
                    resultValue.className = 'result-value ' + result.prediction.toLowerCase();
                    resultContainer.style.display = 'block';
                    
                    // Reset button
                    btnText.style.display = 'block';
                    loader.style.display = 'none';
                }, 800); // Small delay for "AI thinking" feel
            } else {
                alert('Error: ' + result.error);
                btnText.style.display = 'block';
                loader.style.display = 'none';
            }
        } catch (error) {
            console.error('Error:', error);
            alert('Something went wrong. Is the server running?');
            btnText.style.display = 'block';
            loader.style.display = 'none';
        }
    });
});
