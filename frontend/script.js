document.getElementById("evaluateBtn").addEventListener("click", async function () {

    const code = document.getElementById("codeInput").value;

    if (!code) {
        alert("Enter code first!");
        return;
    }

    try {
        const response = await fetch("http://127.0.0.1:5000/evaluate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ code: code })
        });

        const data = await response.json();

        console.log(data); // 🔥 check in browser console

        document.getElementById("result").innerHTML = `
            <h3>Score: ${data.score.toFixed(2)}</h3>
            <p><b>Feedback:</b> ${data.feedback}</p>
            <p><b>Issues:</b> ${data.issues}</p>

            <h4>Model Metrics:</h4>
            <p>MSE: ${data.metrics.mse.toFixed(2)}</p>
            <p>MAE: ${data.metrics.mae.toFixed(2)}</p>
            <p>R2: ${data.metrics.r2.toFixed(2)}</p>
        `;

    } catch (error) {
        console.error(error);
        document.getElementById("result").innerHTML =
            "<p style='color:red;'>Error connecting to backend</p>";
    }

});