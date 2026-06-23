const API_URL = "http://127.0.0.1:8000";

const token =
    localStorage.getItem(
        "token"
    );

if (!token) {

    window.location.href =
        "login.html";
}

const headers = {
    Authorization:
        `Bearer ${token}`
};

async function loadDashboard() {

    try {

        const databases =
            await fetch(
                `${API_URL}/databases`,
                { headers }
            );

        const backups =
            await fetch(
                `${API_URL}/backups`,
                { headers }
            );

        const audits =
            await fetch(
                `${API_URL}/audit-logs`,
                { headers }
            );

        const dbData =
            await databases.json();

        const backupData =
            await backups.json();

        const auditData =
            await audits.json();

        document
            .getElementById(
                "databaseCount"
            )
            .innerText =
            dbData.length;

        document
            .getElementById(
                "backupCount"
            )
            .innerText =
            backupData.length;

        document
            .getElementById(
                "auditCount"
            )
            .innerText =
            auditData.length;

    } catch (error) {

        console.error(error);
    }
}

loadDashboard();

document
    .getElementById(
        "logoutBtn"
    )
    .addEventListener(
        "click",
        () => {

            localStorage.removeItem(
                "token"
            );

            window.location.href =
                "index.html";
        }
    );