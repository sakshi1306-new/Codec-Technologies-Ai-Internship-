/**
 * Premium UI Architecture - Spam Classifier 2.0
 * Pure Vanilla JavaScript
 */

document.addEventListener('DOMContentLoaded', () => {
    // Select Elements
    const elements = {
        emailInput: document.getElementById('email-content'),
        predictBtn: document.getElementById('predict-btn'),
        resetBtn: document.getElementById('reset-btn'),
        resultCard: document.getElementById('result-card'),
        resultBadge: document.getElementById('result-badge'),
        confidenceValue: document.getElementById('confidence-value'),
        confidenceBar: document.getElementById('confidence-bar'),
        predictionText: document.getElementById('prediction-text'),
        insightText: document.getElementById('insight-text'),
        loader: document.getElementById('loader'),
        btnText: document.querySelector('.btn-text'),
        classifierContainer: document.querySelector('.classifier-container')
    };

    // --- Core Logic ---

    elements.predictBtn.addEventListener('click', async () => {
        const content = elements.emailInput.value.trim();

        if (!content) {
            triggerShake(elements.emailInput);
            return;
        }

        startLoading();

        try {
            const response = await fetch('/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ email: content })
            });

            const data = await response.json();

            if (response.ok) {
                displayPremiumResult(data);
            } else {
                showError(data.error || 'Deep analysis failed.');
            }
        } catch (error) {
            console.error('Fetch error:', error);
            showError('Network connectivity lost. Verified backend is unreachable.');
        } finally {
            stopLoading();
        }
    });

    elements.resetBtn.addEventListener('click', () => {
        elements.emailInput.value = '';
        elements.resultCard.classList.add('hidden');
        elements.classifierContainer.classList.remove('state-spam', 'state-safe');

        // Reset bar for animation reset
        elements.confidenceBar.style.width = '0%';

        elements.emailInput.focus();
    });

    // --- UI Enhancement Functions ---

    function startLoading() {
        elements.btnText.textContent = 'NEURAL MAPPING...';
        elements.loader.style.display = 'block';
        elements.predictBtn.disabled = true;
        elements.predictBtn.style.opacity = '0.8';

        // Hide result with a fast fade if visible
        elements.resultCard.style.opacity = '0';
    }

    function stopLoading() {
        elements.btnText.textContent = 'ANALYZE CONTENT';
        elements.loader.style.display = 'none';
        elements.predictBtn.disabled = false;
        elements.predictBtn.style.opacity = '1';
        elements.resultCard.style.opacity = '1';
    }

    function displayPremiumResult(data) {
        const isSpam = data.prediction === 'Spam';

        // 1. Reset Classes
        elements.classifierContainer.classList.remove('state-spam', 'state-safe');

        // 2. Set State Class for global CSS hooks (glows, colors)
        elements.classifierContainer.classList.add(isSpam ? 'state-spam' : 'state-safe');

        // 3. Update Text Content
        elements.predictionText.textContent = data.prediction.toUpperCase();
        elements.resultBadge.textContent = isSpam ? 'Detected' : 'Verified';
        elements.confidenceValue.textContent = data.confidence;

        // 4. Insight Logic
        updateInsight(isSpam, data.confidence);

        // 5. Show Card and Animate Progress Bar
        elements.resultCard.classList.remove('hidden');

        // Small delay to trigger CSS transition after display:block/flex
        setTimeout(() => {
            elements.confidenceBar.style.width = data.confidence;
        }, 50);

        // 6. Smooth Scroll
        elements.resultCard.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    function updateInsight(isSpam, confidence) {
        const confNum = parseFloat(confidence);
        let insight = "";

        if (isSpam) {
            if (confNum > 90) insight = "CRITICAL: High-certainty malicious patterns detected. Content matches known phishing vectors.";
            else insight = "WARNING: Suspicious structure detected. Recommend caution before clicking any embedded links.";
        } else {
            if (confNum > 90) insight = "SECURE: Communication patterns appear authentic and match legitimate interpersonal standards.";
            else insight = "VERIFIED: Content does not show typical spam heuristics. Safe to proceed.";
        }

        elements.insightText.textContent = insight;
    }

    function triggerShake(el) {
        el.style.borderColor = "#ef4444";
        el.animate([
            { transform: 'translateX(0)' },
            { transform: 'translateX(-10px)' },
            { transform: 'translateX(10px)' },
            { transform: 'translateX(-10px)' },
            { transform: 'translateX(0)' }
        ], { duration: 300 });

        setTimeout(() => {
            el.style.borderColor = "";
        }, 1000);
    }

    function showError(msg) {
        alert(msg);
    }
});
