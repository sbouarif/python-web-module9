const token = sessionStorage.getItem("access_token");
const message = document.getElementById("message");
const list = document.getElementById("calculation-list");
let selectedId = null;

if (!token) {
    window.location.href = "/login";
}

async function api(path, options = {}) {
    const response = await fetch(path, {
        ...options,
        headers: {
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json"
        }
    });

    if (response.status === 401) {
        sessionStorage.removeItem("access_token");
        window.location.href = "/login";
        throw new Error("Please log in again.");
    }
    if (response.status === 204) {
        return null;
    }

    const data = await response.json();
    if (!response.ok) {
        throw new Error(data.error || "Request failed.");
    }
    return data;
}

function formData(first, second, operation) {
    const a = Number(document.getElementById(first).value);
    const b = Number(document.getElementById(second).value);
    const type = document.getElementById(operation).value;

    if (!Number.isFinite(a) || !Number.isFinite(b)) {
        throw new Error("Please enter valid numbers.");
    }
    if (type === "Divide" && b === 0) {
        throw new Error("Cannot divide by zero.");
    }
    if (type === "Power" && a === 0 && b < 0) {
        throw new Error("Cannot raise zero to a negative power.");
    }
    if (type === "Power" && a < 0 && !Number.isInteger(b)) {
        throw new Error("Negative bases require a whole-number exponent.");
    }
    return { a, b, type };
}

async function browse() {
    const calculations = await api("/calculations");
    list.replaceChildren();

    for (const calculation of calculations) {
        const item = document.createElement("li");
        const button = document.createElement("button");
        button.textContent = "Read #" + calculation.id;
        button.addEventListener("click", () => readCalculation(calculation.id));
        item.append(button, " " + calculation.type + ": " +
            calculation.a + ", " + calculation.b + " = " + calculation.result);
        list.appendChild(item);
    }

    if (calculations.length === 0) {
        const item = document.createElement("li");
        item.textContent = "No saved calculations.";
        list.appendChild(item);
    }

    const stats = await api("/calculations/summary");
    document.getElementById("summary").textContent =
        "Total: " + stats.total +
        " | Add: " + stats.operations.Add +
        " | Subtract: " + stats.operations.Sub +
        " | Multiply: " + stats.operations.Multiply +
        " | Divide: " + stats.operations.Divide +
        " | Power: " + stats.operations.Power;
}

async function readCalculation(id) {
    try {
        const calculation = await api("/calculations/" + id);
        selectedId = id;
        document.getElementById("details").hidden = false;
        document.getElementById("calculation-details").textContent =
            "#" + id + ": " + calculation.a + " " + calculation.type +
            " " + calculation.b + " = " + calculation.result;
        document.getElementById("edit-a").value = calculation.a;
        document.getElementById("edit-b").value = calculation.b;
        document.getElementById("edit-type").value = calculation.type;
        message.textContent = "";
    } catch (error) {
        message.textContent = error.message;
    }
}

document.getElementById("add-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    try {
        const data = formData("a", "b", "type");
        await api("/calculations", { method: "POST", body: JSON.stringify(data) });
        message.textContent = "Calculation saved.";
        await browse();
    } catch (error) {
        message.textContent = error.message;
    }
});

document.getElementById("edit-form").addEventListener("submit", async (event) => {
    event.preventDefault();
    try {
        const data = formData("edit-a", "edit-b", "edit-type");
        await api("/calculations/" + selectedId, {
            method: "PUT",
            body: JSON.stringify(data)
        });
        message.textContent = "Calculation updated.";
        await browse();
        await readCalculation(selectedId);
        message.textContent = "Calculation updated.";
    } catch (error) {
        message.textContent = error.message;
    }
});

document.getElementById("delete").addEventListener("click", async () => {
    try {
        await api("/calculations/" + selectedId, { method: "DELETE" });
        selectedId = null;
        document.getElementById("details").hidden = true;
        message.textContent = "Calculation deleted.";
        await browse();
    } catch (error) {
        message.textContent = error.message;
    }
});

document.getElementById("refresh").addEventListener("click", async () => {
    try {
        await browse();
    } catch (error) {
        message.textContent = error.message;
    }
});

document.getElementById("logout").addEventListener("click", (event) => {
    event.preventDefault();
    sessionStorage.removeItem("access_token");
    window.location.href = "/login";
});

if (token) {
    browse().catch((error) => { message.textContent = error.message; });
}
