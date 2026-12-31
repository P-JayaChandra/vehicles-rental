document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("booking-form");
  if (!form) return;
  const start = form.querySelector('[name="start_date"]');
  const end = form.querySelector('[name="end_date"]');
  const rate = Number(form.dataset.rate || 0);
  const deposit = Number(form.dataset.deposit || 0);
  const money = n => "₹" + n.toLocaleString("en-IN", {maximumFractionDigits: 2});
  function update() {
    if (start.value) end.min = start.value;
    const a = new Date(start.value + "T00:00:00");
    const b = new Date(end.value + "T00:00:00");
    const days = start.value && end.value ? Math.round((b-a)/86400000) : 0;
    const valid = days > 0;
    document.getElementById("rental-estimate").textContent = valid ? money(days * rate) : "—";
    document.getElementById("deposit-estimate").textContent = money(deposit);
    document.getElementById("total-estimate").textContent = valid ? money(days * rate + deposit) : "Select dates";
  }
  start.addEventListener("change", update);
  end.addEventListener("change", update);
  update();
});
