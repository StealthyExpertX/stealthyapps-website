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
     hide again near the footer. IntersectionObserver avoids forcing layout on load
     (the old getBoundingClientRect() call cost ~0.5 s of style/layout on slow phones). */
  var sticky = document.getElementById("sticky-cta");
  var trig = document.querySelector("[data-sticky-trigger]");
  var footer = document.querySelector(".site-footer");
  if (sticky && trig && "IntersectionObserver" in window) {
    var past = false, nearFooter = false, links = sticky.querySelectorAll("a");
    var set = function () {
      var on = past && !nearFooter;
      sticky.classList.toggle("is-on", on);
      sticky.setAttribute("aria-hidden", on ? "false" : "true");
      for (var i = 0; i < links.length; i++) links[i].tabIndex = on ? 0 : -1;
    };
    set();
    new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.target === trig) past = !e.isIntersecting && e.boundingClientRect.top < 0;
        else nearFooter = e.isIntersecting;
      });
      set();
    }).observe(trig);
    var io2 = new IntersectionObserver(function (es) { nearFooter = es[0].isIntersecting; set(); });
    if (footer) io2.observe(footer);
  }
})();
