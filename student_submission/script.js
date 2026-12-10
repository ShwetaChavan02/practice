
async function demo(operation) {

    let num1 = document.getElementById("num1").value;
    let num2 = document.getElementById("num2").value;

    if (num1 === "" || num2 === "") {
        document.getElementById("result").innerText =
            "Please enter both numbers";
        return;
    }

    try {

        const response = await fetch(
            `http://127.0.0.1:8000/${operation}`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    a: Number(num1),
                    b: Number(num2)
                })
            }
        );

        const data = await response.json();

        if (data.error) {
            document.getElementById("result").innerText =
                data.error;
        } else {
            document.getElementById("result").innerText =
                "Result: " + data.result;
        }

    } catch (error) {

        document.getElementById("result").innerText =
            "Unable to connect to FastAPI server";

        console.log(error);
    }
}
