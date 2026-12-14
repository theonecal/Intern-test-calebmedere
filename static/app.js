const chatLog = document.querySelector("#chat-log");
const chatForm = document.querySelector("#chat-form");
const questionInput = document.querySelector("#question");
const chatStatus = document.querySelector("#chat-status");
const aiToggle = document.querySelector("#ai-toggle");

function addMessage(text, type) {
  const article = document.createElement("article");
  article.className = `message ${type}-message`;

  const author = document.createElement("span");
  author.className = "message-author";
  author.textContent = type === "user" ? "You" : "Course assistant";

  const paragraph = document.createElement("p");
  paragraph.textContent = text;

  article.append(author, paragraph);
  chatLog.appendChild(article);
  chatLog.scrollTop = chatLog.scrollHeight;
}

async function postJson(url, body) {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const data = await response.json();
  if (!response.ok) {
    throw new Error(data.error || "The request could not be completed.");
  }
  return data;
}

chatForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const question = questionInput.value.trim();
  if (!question) return;

  addMessage(question, "user");
  questionInput.value = "";
  chatStatus.textContent = "Checking the course guide...";

  const submitButton = chatForm.querySelector("button[type='submit']");
  submitButton.disabled = true;

  try {
    const result = await postJson("/api/chat", {
      question,
      offline: !aiToggle.checked,
    });
    addMessage(result.answer, "assistant");
  } catch (error) {
    addMessage(error.message, "assistant");
  } finally {
    submitButton.disabled = false;
    chatStatus.textContent = "";
  }
});

questionInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    chatForm.requestSubmit();
  }
});

const deadlineForm = document.querySelector("#deadline-form");
const deadlineResult = document.querySelector("#deadline-result");

deadlineForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  deadlineResult.textContent = "Checking access...";

  try {
    const result = await postJson("/api/deadline", {
      enrolled: document.querySelector("#enrolled").value,
      extensionUsed: document.querySelector("#extension-used").checked,
    });
    deadlineResult.textContent = result.message;
  } catch (error) {
    deadlineResult.textContent = error.message;
  }
});

const progressForm = document.querySelector("#progress-form");
const progressResult = document.querySelector("#progress-result");

progressForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  progressResult.textContent = "Checking progress...";

  try {
    const result = await postJson("/api/progress", {
      quizzesPassed: document.querySelector("#quizzes-passed").value,
      projectPassed: document.querySelector("#project-passed").checked,
    });
    progressResult.textContent = result.message;
  } catch (error) {
    progressResult.textContent = error.message;
  }
});
