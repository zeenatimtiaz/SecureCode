
async function scanCode() {
    const code = document.getElementById("code").value;
    const language = document.getElementById("language").value;
    const resultText = document.getElementById("resultText");
    const scanButton = document.getElementById("scanButton");

    // Check if code is empty
    if (code.trim() === "") {
        resultText.innerHTML =
            '<p class="error-message">Please enter some code first.</p>';
        return;
    }

    // Check supported languages
    if (!["python", "cpp", "c"].includes(language)) {
        resultText.innerHTML =
            '<p class="error-message">This language scanner is not available yet.</p>';
        return;
    }

    scanButton.disabled = true;
    scanButton.innerText = "Scanning...";
    resultText.innerHTML =
        '<p class="loading-message">Analyzing your code...</p>';

    // Select backend endpoint
    const endpoint = language;

    try {
        const response = await fetch(
            `https://securecode-xtpu.onrender.com/scan/${endpoint}`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ code: code })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Scanning failed.");
        }

        const vulnerabilities = data.vulnerabilities;

        // No vulnerabilities found
        if (vulnerabilities.length === 0) {
            resultText.innerHTML = `
                <div class="success-result">
                    <div class="success-icon">✓</div>
                    <h3>No Vulnerabilities Found!</h3>
                    <p>Your code passed the available security checks.</p>
                </div>
            `;
        } else {
            // Count vulnerabilities by severity
            const high = vulnerabilities.filter(
                v => v.severity.toLowerCase() === "high"
            ).length;

            const medium = vulnerabilities.filter(
                v => v.severity.toLowerCase() === "medium"
            ).length;

            const low = vulnerabilities.filter(
                v => v.severity.toLowerCase() === "low"
            ).length;

            let output = `
                <div class="summary">
                    <div class="total-box">
                        <h2>${vulnerabilities.length}</h2>
                        <p>Total Issues</p>
                    </div>

                    <div class="severity-box high">
                        <h2>${high}</h2>
                        <p>High</p>
                    </div>

                    <div class="severity-box medium">
                        <h2>${medium}</h2>
                        <p>Medium</p>
                    </div>

                    <div class="severity-box low">
                        <h2>${low}</h2>
                        <p>Low</p>
                    </div>
                </div>

                <h3 class="issues-heading">
                    Detected Vulnerabilities
                </h3>
            `;

            // Display each vulnerability
            vulnerabilities.forEach(vulnerability => {
                const severity =
                    vulnerability.severity.toLowerCase();

                output += `
                    <div class="vulnerability">
                        <div class="vulnerability-top">
                            <h4>${vulnerability.issue}</h4>

                            <span class="severity-badge ${severity}">
                                ${vulnerability.severity}
                            </span>
                        </div>

                        <p class="line-number">
                            <span>Line Number:</span>
                            ${vulnerability.line}
                        </p>

                        <p class="description">
                            ${vulnerability.description}
                        </p>
                    </div>
                `;
            });

            resultText.innerHTML = output;
        }

    } catch (error) {
        resultText.innerHTML = `
            <p class="error-message">
                Error: ${error.message}
            </p>
        `;

    } finally {
        scanButton.disabled = false;
        scanButton.innerHTML = "<span>⌕</span> Scan Code";
    }
}
