document.getElementById("predict-form").addEventListener("submit", async function (e) {
    e.preventDefault();

    const payload = {
        "Stress Level": parseFloat(document.getElementById("stress").value),
        "Job Satisfaction": parseFloat(document.getElementById("satisfaction").value),
        "Mental Health Absences": parseInt(document.getElementById("absences").value),
        "Burnout Frequency": document.getElementById("burnout").value,
        "Employee Type": document.getElementById("employee_type").value,
        "Department": document.getElementById("department").value,
        "Workplace Factor": document.getElementById("workplace").value,
        "Access to EAPs": document.getElementById("eaps").value
    };

    const resultDiv = document.getElementById("result");
    resultDiv.innerHTML = "⏳ Predicting...";

    try {
        const response = await fetch("/api/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();
        const result = data[0];

        resultDiv.innerHTML = `
      <strong>Prediction:</strong> ${result.turnover_prediction}<br>
      <strong>Probability:</strong> ${result.probability}
    `;
    } catch (error) {
        resultDiv.innerHTML = "❌ Error connecting to API";
        console.error(error);
    }
});
