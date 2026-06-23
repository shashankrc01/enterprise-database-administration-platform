const API_URL = "http://127.0.0.1:8000";

document
    .getElementById("loginForm")
    .addEventListener(
        "submit",
        async (e) => {

            e.preventDefault();

            const username =
                document
                .getElementById("username")
                .value;

            const password =
                document
                .getElementById("password")
                .value;

            try {

                const response =
                    await fetch(
                        `${API_URL}/auth/login`,
                        {
                            method: "POST",

                            headers: {
                                "Content-Type":
                                    "application/json"
                            },

                            body: JSON.stringify({
                                username,
                                password
                            })
                        }
                    );

                const data =
                    await response.json();

                if (!response.ok) {

                    throw new Error(
                        data.detail
                    );
                }

                localStorage.setItem(
                    "token",
                    data.access_token
                );

                window.location.href =
                    "dashboard.html";

            } catch (error) {

                document
                    .getElementById("message")
                    .innerText =
                    error.message;
            }

        }
    );