// PHISHGUARD - AI Phishing URL Scanner

document.addEventListener("DOMContentLoaded", function () {

    const urlInput = document.getElementById("urlInput");
    const scanButton = document.getElementById("scanButton");
    const loading = document.getElementById("loading");
    const result = document.getElementById("result");
    const historyList = document.getElementById("historyList");

    let scanHistory = [];

    // SCAN URL
    async function scanURL() {

        const url = urlInput.value.trim();

        if (!url) {
            showResult("Please enter a URL first.", "error");
            return;
        }

        // Validate URL format
        let formattedURL = url;

        if (!/^https?:\/\//i.test(url)) {
            formattedURL = "https://" + url;
        }

        try {
            const parsedURL = new URL(formattedURL);

            if (!parsedURL.hostname.includes(".")) {
                throw new Error("Invalid URL");
            }

        } catch (error) {
            showResult("Please enter a valid website URL.", "error");
            return;
        }

        // Show loading
        result.classList.add("hidden");
        loading.classList.remove("hidden");

        scanButton.disabled = true;
        scanButton.textContent = "Scanning...";

        try {

            // Send URL to Flask backend
            const response = await fetch("/predict", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    url: formattedURL
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || "Scanning failed.");
            }

            // Display prediction
            const isPhishing = data.prediction === "Phishing";

            result.replaceChildren();

            const heading = document.createElement("h3");
            heading.textContent = isPhishing
                ? "⚠ Potential Phishing Detected"
                : "✓ No Phishing Detected";

            const scannedURL = document.createElement("p");
            scannedURL.textContent = "Scanned URL: " + formattedURL;

            const classification = document.createElement("p");
            classification.textContent =
                "Classification: " + data.prediction;

            const message = document.createElement("p");
            message.textContent = data.message;

            const disclaimer = document.createElement("p");
            disclaimer.className = "disclaimer";
            disclaimer.textContent =
                "This is an ML-based prediction, not a guarantee of website safety.";

            result.append(
                heading,
                scannedURL,
                classification,
                message,
                disclaimer
            );

            showResult(null, isPhishing ? "danger" : "safe");

            addToHistory(formattedURL, data.prediction);

        } catch (error) {

            showResult(
                error.message || "Unable to scan URL. Please try again.",
                "error"
            );

        } finally {

            loading.classList.add("hidden");
            scanButton.disabled = false;
            scanButton.textContent = "Scan URL →";

        }
    }

    // DISPLAY RESULT
    function showResult(message, type) {

        if (message !== null) {
            result.textContent = message;
        }

        result.className = "result " + type;
        result.classList.remove("hidden");

    }

    // ADD TO HISTORY
    function addToHistory(url, prediction) {

        scanHistory.unshift({
            url: url,
            prediction: prediction,
            time: new Date().toLocaleTimeString()
        });

        scanHistory = scanHistory.slice(0, 10);

        displayHistory();

    }

    // DISPLAY HISTORY
    function displayHistory() {

        historyList.replaceChildren();

        if (scanHistory.length === 0) {
            historyList.textContent = "No URLs scanned yet.";
            return;
        }

        scanHistory.forEach(function (item) {

            const historyItem = document.createElement("div");
            historyItem.className = "history-item";

            const urlText = document.createElement("p");
            const strong = document.createElement("strong");

            strong.textContent = item.url;
            urlText.appendChild(strong);

            const statusText = document.createElement("p");

            const status = item.prediction === "Phishing"
                ? "⚠ Phishing"
                : "✓ Legitimate";

            statusText.textContent =
                status + " | " + item.time;

            historyItem.append(urlText, statusText);

            historyList.appendChild(historyItem);

        });

    }

    // CONNECT BUTTON
    scanButton.addEventListener("click", scanURL);

    // PRESS ENTER TO SCAN
    urlInput.addEventListener("keydown", function (event) {

        if (event.key === "Enter") {
            scanURL();
        }

    });

});