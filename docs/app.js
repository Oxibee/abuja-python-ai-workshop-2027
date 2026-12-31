(function () {
  // Interactive 3-day schedule tabs
  const tabs = document.querySelectorAll(".tab-btn");
  const panels = document.querySelectorAll(".day-panel");

  tabs.forEach((btn) => {
    btn.addEventListener("click", () => {
      const targetId = btn.getAttribute("data-target");
      tabs.forEach((t) => t.setAttribute("aria-selected", String(t === btn)));
      panels.forEach((p) => p.classList.toggle("active", p.id === targetId));
    });
  });

  // Pre-registration waitlist email composer
  const form = document.getElementById("waitlist-form");
  const statusEl = document.getElementById("form-status");

  if (form && statusEl) {
    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const name = document.getElementById("applicant-name").value.trim();
      const email = document.getElementById("applicant-email").value.trim();
      const role = document.getElementById("applicant-role").value;
      const level = document.getElementById("applicant-level").value;

      const subject = encodeURIComponent(
        "Waitlist: Abuja Python & Applied AI Workshop 2027"
      );
      const body = encodeURIComponent(
        `Hello Blessing,\n\nI would like to join the waitlist for Abuja Python & Applied AI Workshop 2027 (10–12 June 2027).\n\n` +
          `Full Name: ${name}\n` +
          `Email: ${email}\n` +
          `Background: ${role}\n` +
          `Python Experience: ${level}\n\n` +
          `I agree to abide by the workshop Code of Conduct.\n`
      );

      const mailtoUrl = `mailto:iblessingozioma@gmail.com?subject=${subject}&body=${body}`;
      statusEl.textContent =
        "Opening your email app with your pre-registration details to iblessingozioma@gmail.com…";
      window.location.href = mailtoUrl;
    });
  }
})();
