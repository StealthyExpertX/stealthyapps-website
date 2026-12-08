/* Data Broker Exposure Checklist
   Client-side only. Do not add fetch(), beacons, or analytics here.
   Answers never leave this browser. */
(function () {
  "use strict";

  var form = document.getElementById("checklist-form");
  var results = document.getElementById("results");
  var sticky = document.getElementById("sticky-cta");
  var live = document.getElementById("results-live");
  if (!form || !results) return;

  var BROKERS = [
    { name: "Spokeo", url: "https://www.spokeo.com/optout", kind: "People-search" },
    { name: "Whitepages", url: "https://www.whitepages.com/suppression-requests", kind: "People-search" },
    { name: "BeenVerified", url: "https://www.beenverified.com/app/optout/search", kind: "People-search" },
    { name: "PeopleFinders", url: "https://www.peoplefinders.com/opt-out", kind: "People-search" },
    { name: "Intelius", url: "https://www.intelius.com/opt-out", kind: "People-search" },
    { name: "Radaris", url: "https://radaris.com/control-privacy", kind: "People-search" },
    { name: "FastPeopleSearch", url: "https://www.fastpeoplesearch.com/removal", kind: "People-search" },
    { name: "TruePeopleSearch", url: "https://www.truepeoplesearch.com/removal", kind: "People-search" },
    { name: "Instant Checkmate", url: "https://www.instantcheckmate.com/opt-out/", kind: "People-search" },
    { name: "TruthFinder", url: "https://www.truthfinder.com/opt-out/", kind: "People-search" },
    { name: "Nuwber", url: "https://nuwber.com/removal/link", kind: "People-search" },
    { name: "ClustrMaps", url: "https://clustrmaps.com/bl/opt-out", kind: "People-search" },
    { name: "FamilyTreeNow", url: "https://www.familytreenow.com/optout", kind: "People-search" },
    { name: "That's Them", url: "https://thatsthem.com/optout", kind: "People-search" },
    { name: "CyberBackgroundChecks", url: "https://www.cyberbackgroundchecks.com/removal", kind: "People-search" },
    { name: "Addresses.com", url: "https://www.intelius.com/privacy-center/", kind: "People-search" },
    { name: "411.com", url: "https://www.411.com/your-privacy-choices", kind: "Directory" },
    { name: "US Search", url: "https://www.ussearch.com/privacy/opt-out/", kind: "People-search" },
    { name: "ZoomInfo", url: "https://www.zoominfo.com/trust-center/your-privacy", kind: "Professional directory" },
    { name: "RocketReach", url: "https://rocketreach.co/remove-profile", kind: "Professional directory" }
  ];

  var QUESTIONS = ["region","property","voter","phone","social","records","marketing","already","family","professional"];
  var progressText = document.getElementById("progress-text");
  var progressFill = document.getElementById("progress-fill");
  function updateProgress() {
    var n = QUESTIONS.filter(function (q) { return !!form.querySelector('input[name="' + q + '"]:checked'); }).length;
    if (progressText) progressText.textContent = n + " of " + QUESTIONS.length + " answered";
    if (progressFill) progressFill.style.width = (n / QUESTIONS.length * 100) + "%";
  }
  form.addEventListener("change", updateProgress);
  var SPOT = {
    "People-search sites": "spot-people-search",
    "Property records": "spot-property",
    "Public records": "spot-public-records",
    "Marketing lists": "spot-marketing",
    "Professional directories": "spot-professional"
  };

  function val(name) {
    var field = form.elements[name];
    if (!field) return "";
    if (field.length && field[0] && field[0].type === "radio") {
      var checked = form.querySelector('input[name="' + name + '"]:checked');
      return checked ? checked.value : "";
    }
    return field.value || "";
  }

  function labelFor(level) {
    if (level >= 4) return "Often listed";
    if (level >= 2) return "Sometimes listed";
    return "Less typical";
  }

  function compute() {
    var region = val("region");
    var property = val("property") === "yes";
    var voter = val("voter") === "yes";
    var phone = val("phone") === "yes";
    var social = val("social") === "yes";
    var records = val("records") === "yes";
    var marketing = val("marketing") === "yes";
    var already = val("already") === "yes";
    var family = val("family") === "yes";
    var professional = val("professional") === "yes";

    var people = 2;
    if (region === "us") people += 2;
    if (social) people += 1;
    if (phone) people += 1;
    if (already) people += 2;
    if (family) people += 1;

    var propertyScore = property ? 4 : (region === "us" ? 1 : 0);
    var publicRecords = 0;
    if (voter) publicRecords += 3;
    if (records) publicRecords += 3;
    if (region === "us") publicRecords += 1;

    var marketingScore = 0;
    if (marketing) marketingScore += 3;
    if (phone) marketingScore += 2;
    if (already) marketingScore += 1;

    var professionalScore = professional ? 4 : (social ? 1 : 0);

    return {
      region: region,
      people: Math.min(people, 5),
      property: Math.min(propertyScore, 5),
      publicRecords: Math.min(publicRecords, 5),
      marketing: Math.min(marketingScore, 5),
      professional: Math.min(professionalScore, 5),
      already: already,
      family: family
    };
  }

  function primaryOffer(region) {
    // Optery publishes USA-only customer availability. Incogni lists a broader country set.
    if (region === "us" || region === "") {
      return {
        id: "Optery",
        key: "optery",
        pick: "Suggested for US residents",
        title: "Start with Optery’s free plan, upgrade if you want it automated",
        body: "The free plan shows where you’re listed. Paid plans send and repeat the requests for you. Picked because it has the lowest published paid price and serves the US. Not tested by us yet.",
        facts: ["Free Basic plan", "Core: $3.99/mo, or $39/yr", "Automated removals from 375+ sites on Core (company figure)"],
        href: "https://www.optery.com/pricing/",
        cta: "See Optery’s plans",
        note: "Opens Optery’s official pricing page in a new tab."
      };
    }
    return {
      id: "Incogni",
      key: "incogni",
      pick: "Suggested outside the US",
      title: "Incogni sells in your region and repeats the requests for you",
      body: "Optery serves the US only. Incogni lists the UK, EU, Canada, Switzerland, Norway and more, with 420+ brokers on every plan. Not tested by us yet.",
      facts: ["Standard: $7.99/mo billed yearly ($95.88)", "30-day money-back guarantee", "24/7 live chat on all plans"],
      href: "https://incogni.com/pricing",
      cta: "See Incogni’s plans",
      note: "Opens Incogni’s official pricing page in a new tab."
    };
  }

  var GUIDES = { "Spokeo": "spokeo", "Whitepages": "whitepages", "Intelius": "peopleconnect", "Instant Checkmate": "peopleconnect",
    "TruthFinder": "peopleconnect", "US Search": "peopleconnect", "FastPeopleSearch": "fastpeoplesearch",
    "BeenVerified": "beenverified", "Radaris": "radaris", "FamilyTreeNow": "familytreenow", "TruePeopleSearch": "truepeoplesearch",
    "PeopleFinders": "peoplefinders", "ZoomInfo": "zoominfo", "RocketReach": "rocketreach", "CyberBackgroundChecks": "cyberbackgroundchecks", "That's Them": "thatsthem", "Nuwber": "nuwber" };

  function renderBrokers() {
    var list = document.getElementById("broker-list");
    if (!list) return;
    list.innerHTML = BROKERS.map(function (b) {
      return '<li><span><strong>' + b.name + '</strong><span class="kind">' + b.kind + '</span></span>' +
        '<span class="links">' + (GUIDES[b.name] ? '<a href="/opt-out/' + GUIDES[b.name] + '/">Guide<span class="visually-hidden"> to opting out of ' + b.name + '</span></a>' : '') +
        '<a href="' + b.url + '" rel="noopener noreferrer" target="_blank">Opt-out page<span class="visually-hidden"> for ' + b.name + ' (opens in a new tab)</span></a></span></li>';
    }).join("");
  }

  function renderScores(s) {
    var box = document.getElementById("score-row");
    var items = [
      ["People-search sites", s.people],
      ["Property records", s.property],
      ["Public records", s.publicRecords],
      ["Marketing lists", s.marketing],
      ["Professional directories", s.professional]
    ];
    box.innerHTML = items.map(function (item) {
      var lvl = item[1], on = Math.max(1, Math.min(5, lvl)), cells = "";
      for (var i = 1; i <= 5; i++) cells += '<i' + (i <= on ? ' class="on"' : '') + '></i>';
      var img = SPOT[item[0]];
      return '<div class="meter"><picture><source type="image/avif" srcset="/assets/img/' + img + '-160.avif 1x, /assets/img/' + img + '-320.avif 2x">' +
        '<img src="/assets/img/' + img + '-160.webp" width="160" height="160" alt="" loading="lazy" decoding="async"></picture>' +
        '<h3>' + item[0] + '</h3><div class="bar' + (lvl >= 4 ? ' hi' : '') + '" aria-hidden="true">' + cells + '</div>' +
        '<span class="lvl">' + labelFor(lvl) + '</span></div>';
    }).join("");
  }

  // Visual headline for the results: how many of the five source types scored "often listed".
  // Counted from the answers on this page only; nothing is looked up.
  function renderTally(s) {
    var t = document.getElementById("result-tally");
    if (!t) return;
    var lv = [s.people, s.property, s.publicRecords, s.marketing, s.professional];
    var often = lv.filter(function (x) { return x >= 4; }).length;
    var some = lv.filter(function (x) { return x >= 2 && x < 4; }).length;
    t.innerHTML = often + ' of 5<small>source types often list people who answered like you' + (some ? '; ' + some + ' more sometimes do' : '') + '.</small>';
  }

  function renderOffer(s) {
    var offer = primaryOffer(s.region);
    var root = document.getElementById("primary-offer");
    var commentId = offer.id;
    var facts = offer.facts.map(function (f) { return "<li>" + f + "</li>"; }).join("");
    root.innerHTML =
      '<!-- AFFILIATE_PLACEHOLDER: ' + commentId + ' -->' +
      '<div><p class="pick">' + offer.pick + '</p><h3>' + offer.title + '</h3><p>' + offer.body + '</p></div>' +
      '<div class="offer-cta"><ul class="facts-mini">' + facts + '</ul>' +
      '<a class="btn btn-primary btn-block" target="_blank" rel="nofollow noopener noreferrer" href="' + offer.href + '" data-offer="' + offer.key + '" data-placement="tool-result" data-affiliate-placeholder="' + commentId + '">' + offer.cta + '<span class="visually-hidden"> (opens in a new tab)</span></a>' +
      '<p class="cta-note">' + offer.note + '</p></div>';

    var stickyLink = document.getElementById("sticky-offer-link");
    var stickyLabel = document.getElementById("sticky-offer-label");
    if (stickyLink) {
      stickyLink.href = offer.href;
      stickyLink.setAttribute("data-affiliate-placeholder", commentId);
      stickyLink.setAttribute("data-offer", offer.key);
      stickyLink.textContent = offer.cta;
    }
    if (stickyLabel) {
      stickyLabel.textContent = commentId === "Optery"
        ? "Optery: free plan, paid from $3.99/mo"
        : "Incogni: sells in your region";
    }
  }

  function summaryText(s) {
    var bits = [];
    if (s.already) bits.push("you already know some of this information is public");
    if (s.people >= 4) bits.push("people-search sites often compile records for people in your situation, especially in the US");
    if (s.property >= 3) bits.push("property ownership is frequently published in official records that brokers copy");
    if (s.publicRecords >= 3) bits.push("voter, court, license, or business filings can show up in public-record databases");
    if (s.professional >= 3) bits.push("work-facing directories may list a name, title, or workplace");
    if (!bits.length) {
      return "Based only on your answers, fewer of the usual public sources apply. People-search sites can still list almost anyone, so the starter opt-out list below is still worth a look. This is not a scan of the internet for your records.";
    }
    return "Based only on your answers, " + bits.join("; ") + ". This is an estimate from your answers, not a scan of the internet or proof that a site has your data.";
  }

  function downloadChecklist(s) {
    var offer = primaryOffer(s.region);
    var lines = [
      "Stealthy Apps — Data Broker Exposure Checklist",
      "Generated locally in your browser. Nothing was sent to our servers.",
      "Date (device clock): " + new Date().toISOString(),
      "",
      summaryText(s),
      "",
      "Starter official opt-out or privacy pages:",
      ""
    ];
    BROKERS.forEach(function (b) {
      lines.push("- " + b.name + " (" + b.kind + "): " + b.url);
    });
    lines.push("");
    lines.push("These links can change. Confirm the form on each company’s site before you submit anything.");
    lines.push("If you use a removal service, check the live official plans. Primary mention on your result screen: " + offer.id + " — " + offer.href);
    lines.push("We may later earn a commission from a tracked affiliate link. You never pay more because of that.");
    var blob = new Blob([lines.join("\n")], { type: "text/plain" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = "data-broker-exposure-checklist.txt";
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }

  renderBrokers();

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var err = document.getElementById("form-error");
    var sets = form.querySelectorAll("fieldset"), missing = [];
    for (var i = 0; i < sets.length; i++) {
      var answered = !!sets[i].querySelector("input:checked");
      sets[i].classList.toggle("missing", !answered);
      if (!answered) missing.push(i + 1);
    }
    if (missing.length) {
      if (err) {
        err.textContent = missing.length === 1
          ? "Answer question " + missing[0] + " to see your results."
          : "Answer questions " + missing.join(", ") + " to see your results.";
        err.hidden = false;
      }
      var first = form.querySelector("fieldset.missing");
      first.scrollIntoView({ behavior: "auto", block: "center" });
      var inp = first.querySelector("input"); if (inp) inp.focus({ preventScroll: true });
      return;
    }
    if (err) err.hidden = true;
    var s = compute();
    document.getElementById("result-summary").textContent = summaryText(s);
    renderTally(s);
    renderScores(s);
    renderOffer(s);
    results.hidden = false;
    if (live) live.textContent = "Your checklist results are ready.";
    document.dispatchEvent(new Event("stealthy:results"));
    results.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  });

  var resetBtn = document.getElementById("reset-checklist");
  if (resetBtn) {
    resetBtn.addEventListener("click", function () {
      form.reset();
      results.hidden = true;
      var fsm = form.querySelectorAll("fieldset.missing"); for (var j = 0; j < fsm.length; j++) fsm[j].classList.remove("missing");
      var er = document.getElementById("form-error"); if (er) er.hidden = true;
      updateProgress();
      document.dispatchEvent(new Event("stealthy:results"));
      if (live) live.textContent = "Checklist cleared. Answers were only in this browser.";
      form.scrollIntoView({ behavior: "auto", block: "start" });
    });
  }

  form.addEventListener("change", function (e) {
    var fs = e.target.closest && e.target.closest("fieldset");
    if (fs) fs.classList.remove("missing");
    var err = document.getElementById("form-error");
    if (err && !form.querySelector("fieldset.missing")) err.hidden = true;
  });

  // Return loop without collecting anything: a calendar file made on this device.
  function reminderFile() {
    var d = new Date(); d.setMonth(d.getMonth() + 3);
    function pad(n) { return (n < 10 ? "0" : "") + n; }
    var day = d.getFullYear() + pad(d.getMonth() + 1) + pad(d.getDate());
    var nd = new Date(d.getTime() + 86400000);
    var next = nd.getFullYear() + pad(nd.getMonth() + 1) + pad(nd.getDate());
    var now = new Date().toISOString().replace(/[-:]/g, "").split(".")[0] + "Z";
    var ics = [
      "BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Stealthy Apps//Exposure Checklist//EN", "BEGIN:VEVENT",
      "UID:" + now + "-recheck@stealthyapps.com", "DTSTAMP:" + now,
      "DTSTART;VALUE=DATE:" + day, "DTEND;VALUE=DATE:" + next,
      "SUMMARY:Re-check people-search listings",
      "DESCRIPTION:Listings often come back. Re-run the checklist and repeat any opt-outs: https://stealthyapps.com/tools/data-broker-exposure-checklist/",
      "URL:https://stealthyapps.com/tools/data-broker-exposure-checklist/",
      "END:VEVENT", "END:VCALENDAR"
    ].map(function (l) {
      var out = ""; while (l.length > 73) { out += l.slice(0, 73) + "\r\n "; l = l.slice(73); } return out + l;
    }).join("\r\n");
    var blob = new Blob([ics], { type: "text/calendar" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url; a.download = "recheck-data-brokers.ics";
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }
  var remindBtn = document.getElementById("remind-checklist");
  if (remindBtn) remindBtn.addEventListener("click", reminderFile);

  var downloadBtn = document.getElementById("download-checklist");
  if (downloadBtn) {
    downloadBtn.addEventListener("click", function () {
      downloadChecklist(compute());
    });
  }
})();
