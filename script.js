// ---- Contact form settings -------------------------------------------------
// FORM_ENDPOINT: URL of a form-to-email service (e.g. Formspree, Web3Forms,
// Netlify Forms) that accepts a JSON POST. Leave empty to fall back to opening
// the visitor's own email program addressed to CONTACT_EMAIL.
const FORM_ENDPOINT = "";
const CONTACT_EMAIL = "hello@example.com"; // TODO: replace with Jodi's address
// ---------------------------------------------------------------------------

const form = document.getElementById("contact-form");
const statusEl = document.getElementById("form-status");

function setStatus(text, kind) {
  statusEl.textContent = text;
  statusEl.className = "form-status" + (kind ? " " + kind : "");
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  let firstInvalid = null;
  for (const el of form.querySelectorAll("[required]")) {
    const bad = !el.value.trim() || !el.checkValidity();
    el.closest(".field").classList.toggle("invalid", bad);
    if (bad && !firstInvalid) firstInvalid = el;
  }
  if (firstInvalid) {
    setStatus("Please fill in your name, a valid email and a short message.", "error");
    firstInvalid.focus();
    return;
  }

  const data = Object.fromEntries(new FormData(form));
  if (data._gotcha) return; // spam bots fill the hidden field
  delete data._gotcha;

  if (!FORM_ENDPOINT) {
    const subject = `Enquiry — ${data.type} (${data.location})`;
    const body =
      `Name: ${data.name}\nCompany: ${data.company || "-"}\nEmail: ${data.email}\nPhone: ${data.phone || "-"}\n` +
      `Looking for: ${data.type}\nLocation: ${data.location}\n\n${data.message}`;
    window.location.href =
      `mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    setStatus("Your email program should open with the message ready to send.", "ok");
    return;
  }

  const button = form.querySelector("button[type=submit]");
  button.disabled = true;
  setStatus("Sending…");
  try {
    const res = await fetch(FORM_ENDPOINT, {
      method: "POST",
      headers: { "Content-Type": "application/json", Accept: "application/json" },
      body: JSON.stringify(data),
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    form.reset();
    setStatus("Thanks — your message has been sent. I'll be in touch soon.", "ok");
  } catch (err) {
    setStatus(`Sorry, that didn't send. Please email ${CONTACT_EMAIL} instead.`, "error");
  } finally {
    button.disabled = false;
  }
});

// ---- Navigation: mobile drawer, section rail, active-section highlight ------
const nav = document.getElementById("site-nav");
const toggle = document.querySelector(".nav-toggle");
const backdrop = document.querySelector(".nav-backdrop");

function setMenu(open) {
  document.body.classList.toggle("nav-open", open);
  toggle.setAttribute("aria-expanded", String(open));
  toggle.setAttribute("aria-label", open ? "Close menu" : "Menu");
  backdrop.hidden = !open;
}
toggle.addEventListener("click", () => setMenu(!document.body.classList.contains("nav-open")));
backdrop.addEventListener("click", () => setMenu(false));
nav.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && document.body.classList.contains("nav-open")) { setMenu(false); toggle.focus(); }
});
window.matchMedia("(min-width: 901px)").addEventListener("change", (e) => { if (e.matches) setMenu(false); });

// Side rail on wide screens, built from the same links as the menu.
const rail = document.createElement("nav");
rail.className = "rail";
rail.setAttribute("aria-label", "Sections");
for (const link of nav.querySelectorAll("a")) {
  const a = document.createElement("a");
  a.href = link.getAttribute("href");
  a.innerHTML = '<span class="label"></span><span class="tick"></span>';
  a.querySelector(".label").textContent = link.textContent;
  rail.appendChild(a);
}
document.body.appendChild(rail);

// Highlight whichever section is in the middle of the screen.
const spy = new IntersectionObserver((entries) => {
  for (const entry of entries) {
    if (!entry.isIntersecting) continue;
    const href = "#" + entry.target.id;
    for (const a of document.querySelectorAll("#site-nav a, .rail a")) {
      const on = a.getAttribute("href") === href;
      a.classList.toggle("active", on);
      if (on) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
    }
  }
}, { rootMargin: "-45% 0px -50% 0px" });
for (const link of nav.querySelectorAll("a")) {
  const section = document.querySelector(link.getAttribute("href"));
  if (section) spy.observe(section);
}
