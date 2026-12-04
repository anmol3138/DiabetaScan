
const form = document.getElementById("predictionForm");

const resultBox = document.getElementById("result");
const resultMessage = document.getElementById("resultMessage");
const resultProbability = document.getElementById("resultProbability");
const probabilityBar = document.getElementById("probabilityBar");
const historyBody = document.getElementById("historyBody");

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

        // Add prediction to history
        const emptyRow = historyBody.querySelector(".empty-row");

        if (emptyRow) {
            emptyRow.remove();
        }

        const row = document.createElement("tr");

        const dateCell = document.createElement("td");
        dateCell.textContent = new Date().toLocaleString();

        const resultCell = document.createElement("td");
        resultCell.textContent = result.message;

        const probabilityCell = document.createElement("td");
        probabilityCell.textContent =
            result.estimated_probability + "%";

        row.appendChild(dateCell);
        row.appendChild(resultCell);
        row.appendChild(probabilityCell);

        historyBody.prepend(row);

    } catch (error) {

        console.error("Prediction Error:", error);

        resultMessage.textContent =
            "Unable to connect to the prediction service.";

        resultProbability.textContent =
            "Please check the Flask server and try again.";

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
