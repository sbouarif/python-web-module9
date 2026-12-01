const form = document.querySelector("form");
const message = document.getElementById("message");

form.addEventListener("submit", async (event) => {
    event.preventDefault();
    message.textContent = "";

    const username = document.getElementById("username").value.trim();
    const password = document.getElementById("password").value;
    const isRegister = form.id === "register-form";
    const data = { username, password };

    if (!username || !password) {
        message.textContent = "Please fill in all fields.";
        return;
    }

    if (isRegister) {
        data.email = document.getElementById("email").value.trim();
        if (username.length < 3 || password.length < 8 || !data.email) {
            message.textContent = "Please check your registration details.";
            return;
        }
    }

    try {
        const response = await fetch(isRegister ? "/users/register" : "/users/login", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });
        const result = await response.json();

        if (!response.ok) {
            message.textContent = result.error || "Please check your information.";
            return;
        }

        if (isRegister) {
            message.textContent = "Registration successful! You can now log in.";
        } else {
            sessionStorage.setItem("access_token", result.access_token);
            const profileResponse = await fetch("/users/me", {
                headers: { "Authorization": "Bearer " + result.access_token }
            });
            if (profileResponse.ok) {
                message.textContent = "Login successful!";
            } else {
                sessionStorage.removeItem("access_token");
                message.textContent = "Login could not be verified.";
            }
        }
    } catch (error) {
        message.textContent = "Could not connect to the server.";
    }
});
