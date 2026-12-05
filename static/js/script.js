
const form = document.getElementById("predictionForm");

const resultBox = document.getElementById("result");
const resultMessage = document.getElementById("resultMessage");
const resultProbability = document.getElementById("resultProbability");
const probabilityBar = document.getElementById("probabilityBar");
const historyBody = document.getElementById("historyBody");


// Load prediction history from MySQL
async function loadHistory() {

    try {

        const response = await fetch(
    window.location.origin + "/history"
);
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to load history");
        }

        historyBody.innerHTML = "";

        if (data.history.length === 0) {

            const row = document.createElement("tr");
            row.classList.add("empty-row");

            const cell = document.createElement("td");
            cell.colSpan = 3;
            cell.textContent = "No predictions yet.";

            row.appendChild(cell);
            historyBody.appendChild(row);

            return;
        }

        data.history.forEach(record => {

            const row = document.createElement("tr");

            const dateCell = document.createElement("td");
            dateCell.textContent = record.created_at;

            const resultCell = document.createElement("td");
            resultCell.textContent = record.model_result;

            const probabilityCell = document.createElement("td");
            probabilityCell.textContent = record.probability + "%";

            row.appendChild(dateCell);
            row.appendChild(resultCell);
            row.appendChild(probabilityCell);

            historyBody.appendChild(row);

        });

    } catch (error) {

        console.error("History Error:", error);

        historyBody.innerHTML = "";

        const row = document.createElement("tr");
        const cell = document.createElement("td");

        cell.colSpan = 3;
        cell.textContent = "Unable to load prediction history.";

        row.appendChild(cell);
        historyBody.appendChild(row);
    }
}


// Prediction form submission
form.addEventListener("submit", async function (event) {

    event.preventDefault();

    const inputs = form.querySelectorAll("input");

    // Validate inputs
    for (const input of inputs) {

        const value = Number(input.value);

        if (
            input.value.trim() === "" ||
            !Number.isFinite(value) ||
            value < 0
        ) {
            alert("Please enter valid non-negative values.");
            input.focus();
            return;
        }
    }

    // Collect form data
    const formData = new FormData(form);
    const data = {};

    formData.forEach((value, key) => {
        data[key] = Number(value);
    });

    const submitButton = form.querySelector('button[type="submit"]');

    // Loading state
    resultBox.hidden = false;
    resultMessage.textContent = "Analyzing your input...";
    resultProbability.textContent = "";
    probabilityBar.style.width = "0%";

    submitButton.disabled = true;
    submitButton.textContent = "Analyzing...";

    try {

        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Prediction failed");
        }

        // Display result
        resultMessage.textContent = result.message;

        resultProbability.textContent =
            "Model-estimated probability: " +
            result.estimated_probability + "%";

        probabilityBar.style.width =
            result.estimated_probability + "%";

        // Reload history from MySQL
        await loadHistory();

    } catch (error) {

        console.error("Prediction Error:", error);

        resultMessage.textContent =
            "Unable to complete the prediction.";

        resultProbability.textContent = error.message;

    } finally {

        submitButton.disabled = false;
        submitButton.textContent = "Get Result";
    }

});


// Reset functionality
form.addEventListener("reset", function () {

    resultBox.hidden = true;
    resultMessage.textContent = "";
    resultProbability.textContent = "";
    probabilityBar.style.width = "0%";

});


// Load history when page opens
document.addEventListener("DOMContentLoaded", loadHistory);
