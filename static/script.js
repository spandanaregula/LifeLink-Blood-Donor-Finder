// Small client-side enhancement: automatically focus the first form field.
document.addEventListener("DOMContentLoaded", () => {
  const firstInput = document.querySelector(".form-card input");
  if (firstInput) firstInput.setAttribute("autocomplete", "on");
});
