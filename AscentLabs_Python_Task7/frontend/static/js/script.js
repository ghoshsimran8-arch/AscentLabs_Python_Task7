const $ = (id) => document.getElementById(id);

const checkerForm = $("checkerForm");
const passwordInput = $("passwordInput");
const togglePassword = $("togglePassword");
const scoreValue = $("scoreValue");
const meterFill = $("meterFill");
const ratingLabel = $("ratingLabel");
const lengthLabel = $("lengthLabel");
const adviceText = $("adviceText");

togglePassword.addEventListener("click", () => {
  const showing = passwordInput.type === "text";
  passwordInput.type = showing ? "password" : "text";
  togglePassword.setAttribute("aria-label", showing ? "Show password" : "Hide password");
  togglePassword.textContent = showing ? "◎" : "◉";
});

checkerForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const password = passwordInput.value;
  if (!password) {
    adviceText.textContent = "Enter a password first to run the analysis.";
    passwordInput.focus();
    return;
  }
  const button = checkerForm.querySelector("button[type=submit]");
  button.disabled = true;
  button.textContent = "Analysing…";
  try {
    const response = await fetch("/api/check", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({password})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Unable to analyse this password.");
    scoreValue.innerHTML = `${data.score}<small>/100</small>`;
    meterFill.style.width = `${data.score}%`;
    ratingLabel.textContent = data.rating;
    lengthLabel.textContent = `${data.length} characters`;
    adviceText.textContent = data.advice;
    document.querySelectorAll("[data-check]").forEach((item) => {
      const passed = Boolean(data.checks[item.dataset.check]);
      item.classList.toggle("passed", passed);
      item.querySelector(".criterion-mark").textContent = passed ? "✓" : "○";
    });
  } catch (error) {
    adviceText.textContent = error.message;
  } finally {
    button.disabled = false;
    button.innerHTML = 'Analyse password <span>→</span>';
  }
});

const lengthSlider = $("lengthSlider");
lengthSlider.addEventListener("input", () => $("lengthValue").textContent = lengthSlider.value);

async function generatePassword() {
  const button = $("generateButton");
  button.disabled = true;
  button.textContent = "Generating…";
  $("copyFeedback").textContent = "";
  const options = {
    length: Number(lengthSlider.value),
    uppercase: $("uppercase").checked,
    lowercase: $("lowercase").checked,
    numbers: $("numbers").checked,
    symbols: $("symbols").checked,
    exclude_confusing: $("excludeConfusing").checked
  };
  try {
    const response = await fetch("/api/generate", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(options)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Could not generate a password.");
    $("generatedPassword").textContent = data.password;
    $("generatedPassword").dataset.value = data.password;
  } catch (error) {
    $("generatedPassword").textContent = error.message;
    delete $("generatedPassword").dataset.value;
  } finally {
    button.disabled = false;
    button.textContent = "✦ Generate password";
  }
}
$("generateButton").addEventListener("click", generatePassword);
$("refreshButton").addEventListener("click", generatePassword);

$("copyButton").addEventListener("click", async () => {
  const value = $("generatedPassword").dataset.value;
  if (!value) {
    $("copyFeedback").textContent = "Generate a password first.";
    return;
  }
  try {
    await navigator.clipboard.writeText(value);
    $("copyFeedback").textContent = "Copied to clipboard!";
  } catch {
    $("copyFeedback").textContent = "Clipboard access unavailable. Select and copy the password manually.";
  }
});

$("themeToggle").addEventListener("click", () => {
  document.body.classList.toggle("light");
  $("themeToggle").setAttribute("aria-label", document.body.classList.contains("light") ? "Switch to dark theme" : "Switch to light theme");
});
