const referral = document.getElementById("referral");
const button = document.getElementById("copy-link");
const status = document.getElementById("copy-status");

if (navigator.clipboard && window.isSecureContext) {
  button.hidden = false;
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(referral.href);
      status.textContent = "Referral-link gekopieerd.";
    } catch {
      status.textContent = "Kopieer deze link: " + referral.href;
    }
  });
}
