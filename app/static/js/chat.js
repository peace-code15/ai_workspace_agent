const form = document.getElementById("chat-form");
const input = document.getElementById("query-input");
const chatBox = document.getElementById("chat-box");
const sendBtn = document.getElementById("send-btn");
const statusBadge = document.getElementById("status-badge");
const suggestionButtons = document.querySelectorAll(".suggestion");

function setStatus(text, mode = "ready") {
  statusBadge.textContent = text;
  statusBadge.classList.remove("busy", "error");
  if (mode === "busy") statusBadge.classList.add("busy");
  if (mode === "error") statusBadge.classList.add("error");
}

function appendMessage(text, type = "assistant") {
  const article = document.createElement("article");
  article.className = `message ${type}`;
  const p = document.createElement("p");
  p.textContent = text;
  article.appendChild(p);
  chatBox.appendChild(article);
  chatBox.scrollTop = chatBox.scrollHeight;
}

async function submitQuery(query) {
  appendMessage(query, "user");
  sendBtn.disabled = true;
  setStatus("Thinking...", "busy");

  try {
    const res = await fetch("/query", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query }),
    });

    if (!res.ok) {
      throw new Error(`Request failed with status ${res.status}`);
    }

    const data = await res.json();
    appendMessage(data.response ?? "No response received.", "assistant");
    setStatus("Ready");
  } catch (err) {
    appendMessage(`Error: ${err.message}`, "error");
    setStatus("Error", "error");
  } finally {
    sendBtn.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const query = input.value.trim();
  if (!query) return;
  input.value = "";
  await submitQuery(query);
});

input.addEventListener("keydown", async (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    e.preventDefault();
    const query = input.value.trim();
    if (!query) return;
    input.value = "";
    await submitQuery(query);
  }
});

suggestionButtons.forEach((btn) => {
  btn.addEventListener("click", async () => {
    const prompt = btn.getAttribute("data-prompt");
    if (!prompt) return;
    await submitQuery(prompt);
  });
});
