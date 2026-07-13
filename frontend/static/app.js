const chatLog = document.querySelector("#chatLog");
const chatForm = document.querySelector("#chatForm");
const messageInput = document.querySelector("#messageInput");
const statusText = document.querySelector("#statusText");
const pulse = document.querySelector(".pulse");
const skillsList = document.querySelector("#skillsList");
const clearChat = document.querySelector("#clearChat");

const welcome =
  "Jarvis online. Try help, time, remember my favorite color is blue, calculate 12 * (5 + 3), or system.";

function addMessage(text, sender) {
  const item = document.createElement("div");
  item.className = `message ${sender}`;
  item.textContent = text;
  chatLog.appendChild(item);
  chatLog.scrollTop = chatLog.scrollHeight;
}

async function sendMessage(message) {
  addMessage(message, "user");
  messageInput.value = "";
  messageInput.disabled = true;

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });

    if (!response.ok) {
      throw new Error("Request failed");
    }

    const data = await response.json();
    addMessage(data.reply, "jarvis");
  } catch (error) {
    addMessage("I could not reach the backend. Check that the server is running.", "jarvis");
  } finally {
    messageInput.disabled = false;
    messageInput.focus();
  }
}

async function loadHealth() {
  try {
    const response = await fetch("/api/health");
    const data = await response.json();
    statusText.textContent = `${data.name} online`;
    pulse.classList.add("online");
  } catch (error) {
    statusText.textContent = "Backend offline";
  }
}

async function loadSkills() {
  try {
    const response = await fetch("/api/skills");
    const skills = await response.json();
    skillsList.replaceChildren(
      ...skills.map((skill) => {
        const item = document.createElement("div");
        item.className = "skill";

        const name = document.createElement("strong");
        name.textContent = skill.name;

        const description = document.createElement("span");
        description.textContent = skill.description;

        item.append(name, description);
        return item;
      }),
    );
  } catch (error) {
    skillsList.textContent = "Skills unavailable.";
  }
}

chatForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const message = messageInput.value.trim();
  if (message) {
    sendMessage(message);
  }
});

document.querySelectorAll("[data-prompt]").forEach((button) => {
  button.addEventListener("click", () => sendMessage(button.dataset.prompt));
});

clearChat.addEventListener("click", () => {
  chatLog.replaceChildren();
  addMessage(welcome, "jarvis");
});

addMessage(welcome, "jarvis");
loadHealth();
loadSkills();

