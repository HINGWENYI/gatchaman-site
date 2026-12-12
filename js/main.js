/* Science Ninja Team Gatchaman — official site scripts
   FAQ accordions, demo form handlers, current-year footer refresh. */
(function () {
  "use strict";

  /* ---------- FAQ accordions ---------- */
  document.querySelectorAll(".faq-q").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var answer = document.getElementById(btn.getAttribute("aria-controls"));
      var open = btn.getAttribute("aria-expanded") === "true";
      btn.setAttribute("aria-expanded", open ? "false" : "true");
      if (answer) {
        answer.style.maxHeight = open ? "0px" : answer.scrollHeight + "px";
      }
    });
  });

  /* ---------- Demo newsletter handler (no backend) ---------- */
  window.handleNewsletterSubmit = function (event) {
    event.preventDefault();
    var email = document.getElementById("nl-email");
    var status = document.getElementById("newsletter-status");
    if (!email || !status) return false;
    if (email.value.indexOf("@") === -1) {
      status.textContent = "Please enter a valid email address.";
      return false;
    }
    status.textContent = "Thank you — you are on the dispatch list. (Demo form; no data is stored.)";
    email.value = "";
    return false;
  };

  /* ---------- Demo contact handler (no backend) ---------- */
  window.handleContactSubmit = function (event) {
    event.preventDefault();
    var status = document.getElementById("contact-status");
    if (status) {
      status.textContent = "Message received — the committee will reply by email. (Demo form; no data is stored.)";
    }
    return false;
  };
})();
