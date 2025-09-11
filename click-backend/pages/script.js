document.addEventListener("DOMContentLoaded", () => {
  const generateBtn = document.getElementById("generateBtn");
  const generateNewBtn = document.getElementById("generateNewBtn");
  const shortURLInput = document.getElementById("shortURL");
  const copyBtn = document.getElementById("copyBtn");
  const longURLInput = document.getElementById("longURL");

  generateBtn.addEventListener("click", async () => {
    const longURL = longURLInput.value.trim();
    if (!longURL) {
      alert("Please enter a URL");
      return;
    }

    try {
      const response = await fetch("/get-short-url", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url: longURL }),
      });
      console.log(":: response ", response);

      if (!response.ok) {
        const data = await response.json();
        alert(data.detail || "Error generating short URL");
        return;
      } else {
      }

      const data = await response.json();

      shortURLInput.value = data.shortURL;
      shortURLInput.addEventListener("click", () => {
        window.open(shortURLInput.value, "_target");
      });
      generateBtn.style.display = "none";
      generateNewBtn.style.display = "inline-block";
    } catch (error) {
      alert("Network error");
      console.log(error);
    }
  });

  copyBtn.addEventListener("click", () => {
    shortURLInput.select();
    shortURLInput.setSelectionRange(0, 99999);
    navigator.clipboard.writeText(shortURLInput.value);
    alert("Copied to clipboard!");
  });

  generateNewBtn.addEventListener("click", () => {
    longURLInput.value = "";
    shortURLInput.value = "";
    // resultBox.style.display = "none";
    generateNewBtn.style.display = "none";
    generateBtn.style.display = "bloc";
    longURLInput.focus();
  });
});
