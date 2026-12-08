/* Opt-out tracker: remembers which opt-outs you marked done, only in this browser (localStorage).
   Nothing is sent anywhere. Key: "sa-optout-v1" -> {"Spokeo": "2026-12-08", ...} */
(function () {
  "use strict";
  var KEY = "sa-optout-v1", list = document.querySelector("[data-tracker]");
  if (!list) return;
  var store = {};
  try { store = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { store = {}; }
  var rows = list.querySelectorAll("li[data-broker]"), total = rows.length;
  var status = document.getElementById("tracker-status"), clear = document.getElementById("tracker-clear");
  function save() { try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) {} }
  function fmt(d) { var p = d.split("-"); return new Date(+p[0], +p[1] - 1, +p[2]).toLocaleDateString(undefined, { month: "short", day: "numeric" }); }
  function render() {
    var done = 0;
    Array.prototype.forEach.call(rows, function (li) {
      var n = li.getAttribute("data-broker"), cb = li.querySelector("input"), when = li.querySelector(".when"), d = store[n];
      cb.checked = !!d; li.classList.toggle("is-done", !!d); when.textContent = d ? "Done " + fmt(d) : "";
      if (d) done++;
    });
    if (status) status.textContent = done + " of " + total + " marked done" + (done ? ". Saved in this browser only." : ".");
    if (clear) clear.hidden = !done;
  }
  list.addEventListener("change", function (e) {
    var li = e.target.closest("li[data-broker]"); if (!li) return;
    var n = li.getAttribute("data-broker"), t = new Date();
    if (e.target.checked) store[n] = t.getFullYear() + "-" + String(t.getMonth() + 1).padStart(2, "0") + "-" + String(t.getDate()).padStart(2, "0");
    else delete store[n];
    save(); render();
  });
  if (clear) clear.addEventListener("click", function () { store = {}; save(); render(); status && status.focus(); });
  document.documentElement.classList.add("tracker-on");
  render();
})();
