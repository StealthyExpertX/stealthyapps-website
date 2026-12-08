/* Shared layout behavior for Stealthy Apps.
   No analytics here. The analytics hook is an empty comment in each page <head>.
   Offer links carry data-offer / data-placement for future click tracking. */
(function () {
  "use strict";
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });

  /* Sticky CTA: show once the reader has scrolled past the verdict or offer,
     hide again near the footer. */
  var sticky = document.getElementById("sticky-cta");
  var footer = document.querySelector(".site-footer");
  if (sticky) {
    var ticking = false;
    var update = function () {
      ticking = false;
      var trig = document.querySelector("[data-sticky-trigger]");
      if (!trig || trig.offsetParent === null) { sticky.classList.remove("is-on"); return; }
      var past = trig.getBoundingClientRect().bottom < 0;
      var nearFooter = footer && footer.getBoundingClientRect().top < window.innerHeight;
      var on = past && !nearFooter;
      sticky.classList.toggle("is-on", on);
      sticky.setAttribute("aria-hidden", on ? "false" : "true");
      sticky.querySelectorAll("a").forEach(function (a) { a.tabIndex = on ? 0 : -1; });
    };
    window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    window.addEventListener("resize", update);
    document.addEventListener("stealthy:results", update);
    update();
  }
})();
