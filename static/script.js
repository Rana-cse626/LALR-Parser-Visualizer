// Small UX helper: select the expression field when page opens.
document.addEventListener("DOMContentLoaded", () => {
  const field = document.querySelector("#expression");
  if (field) field.focus();
});
