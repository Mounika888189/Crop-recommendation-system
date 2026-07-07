const form = document.getElementById("cropForm");

form.addEventListener("submit", async function (e) {

    e.preventDefault();

    const data = {

        N: Number(document.getElementById("N").value),

        P: Number(document.getElementById("P").value),

        K: Number(document.getElementById("K").value),

        temperature: Number(document.getElementById("temperature").value),

        humidity: Number(document.getElementById("humidity").value),

        ph: Number(document.getElementById("ph").value),

        rainfall: Number(document.getElementById("rainfall").value)

    };

    try {

        const response = await fetch("http://127.0.0.1:8000/api/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });

        const result = await response.json();

        document.getElementById("result").style.display="block";

        document.getElementById("cropName").innerHTML =
        result.recommended_crop.toUpperCase();

    } catch (error) {

        document.getElementById("result").innerHTML =
            "❌ Error connecting to API";

        console.log(error);

    }

});