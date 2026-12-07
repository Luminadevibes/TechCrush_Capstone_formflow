
const form = document.getElementById("submissionForm");
const statusMessage = document.getElementById("status");
const submissionsContainer = document.getElementById("submissions");

async function loadSubmissions() {
    try {
        const response = await fetch("/api/submissions");
        if (!response.ok) throw new Error("Could not load submissions");

        const submissions = await response.json();

        submissionsContainer.innerHTML = "";

        submissions.forEach(item => {
            const entry = document.createElement("div");
            entry.className = "submission";

            const heading = document.createElement("strong");
            heading.textContent = item.name;

            const email = document.createElement("p");
            email.textContent = item.email;

            const message = document.createElement("p");
            message.textContent = item.message;

            entry.append(heading, email, message);
            submissionsContainer.appendChild(entry);
        });
    } catch (error) {
        statusMessage.textContent = error.message;
    }
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const submission = {
        name: document.getElementById("name").value,
        email: document.getElementById("email").value,
        message: document.getElementById("message").value
    };

    try {
        const response = await fetch("/api/submissions", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(submission)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Submission failed");
        }

        statusMessage.textContent = "Form submitted successfully!";
        form.reset();
        await loadSubmissions();
    } catch (error) {
        statusMessage.textContent = error.message;
    }
});

loadSubmissions();
