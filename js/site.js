/* Shared layout behavior for Stealthy Apps.
   Analytics hook lives in each page <head> as an empty comment.
   Do not invent a Google Analytics or Plausible measurement ID here. */

(function () {
  var header = document.querySelector(".site-header");
  var toggle = document.querySelector(".nav-toggle");
  var links = document.querySelector(".nav-links");
  if (toggle && header && links) {
    toggle.addEventListener("click", function () {
      var open = header.classList.toggle("is-open");
      links.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });
})();
