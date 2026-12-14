// Timer berjalan di browser. Saat habis, jawaban dikirim sebagai tidak dijawab.
document.addEventListener("DOMContentLoaded", () => {
  const timerBox = document.querySelector(".timer[data-seconds]");
  const form = document.getElementById("answer-form");
  if (!timerBox || !form) return;
  let remaining = Number(timerBox.dataset.seconds || 20);
  const output = document.getElementById("timer");
  const timeoutField = document.getElementById("timeout");
  const tick = () => {
    output.textContent = remaining;
    if (remaining <= 0) {
      timeoutField.value = "1";
      form.querySelectorAll('input[name="jawaban"]').forEach(el => el.required = false);
      form.submit();
      return;
    }
    remaining -= 1;
    window.setTimeout(tick, 1000);
  };
  tick();
});
