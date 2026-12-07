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
    { name: "Radaris", url: "https://radaris.com/page/how-to-remove", kind: "People-search" },
    { name: "FastPeopleSearch", url: "https://www.fastpeoplesearch.com/removal", kind: "People-search" },
    { name: "TruePeopleSearch", url: "https://www.truepeoplesearch.com/removal", kind: "People-search" },
    { name: "Instant Checkmate", url: "https://www.instantcheckmate.com/opt-out/", kind: "People-search" },
    { name: "TruthFinder", url: "https://www.truthfinder.com/opt-out/", kind: "People-search" },
    { name: "Nuwber", url: "https://nuwber.com/removal", kind: "People-search" },
    { name: "ClustrMaps", url: "https://clustrmaps.com/bl/opt-out", kind: "People-search" },
    { name: "FamilyTreeNow", url: "https://www.familytreenow.com/optout", kind: "People-search" },
    { name: "That's Them", url: "https://thatsthem.com/optout", kind: "People-search" },
    { name: "CyberBackgroundChecks", url: "https://www.cyberbackgroundchecks.com/removal", kind: "People-search" },
    { name: "Addresses.com", url: "https://www.addresses.com/optout", kind: "People-search" },
    { name: "411.com", url: "https://www.411.com/optout", kind: "Directory" },
    { name: "US Search", url: "https://www.ussearch.com/privacy/opt-out/", kind: "People-search" },
    { name: "ZoomInfo", url: "https://www.zoominfo.com/about/privacy", kind: "Professional directory" },
    { name: "RocketReach", url: "https://rocketreach.co/privacy", kind: "Professional directory" }
  ];

  var regionQuestion = form.querySelector("#q-region");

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
        title: "A removal service can repeat the requests for you",
        body: "Optery publishes a free Basic plan with self-service opt-out tools, plus paid plans that send automated removal requests. That is a close match if you want help after this checklist. We have not yet run a hands-on test of Optery.",
        href: "https://www.optery.com/pricing/",
        cta: "See Optery’s official plans",
        note: "Affiliate link pending — this currently goes to Optery’s official pricing page. You never pay more if a tracked link is added later."
      };
    }
    return {
      id: "Incogni",
      title: "A removal service that lists your region may be a closer match",
      body: "Optery’s published customer availability is the United States. Incogni’s pricing page lists support in the US, UK, EU, Canada, and several nearby countries. We have not yet run a hands-on test of either service.",
      href: "https://incogni.com/pricing",
      cta: "See Incogni’s official plans",
      note: "Affiliate link pending — this currently goes to Incogni’s official pricing page. You never pay more if a tracked link is added later."
    };
  }

  function renderBrokers() {
    var list = document.getElementById("broker-list");
    if (!list) return;
    list.innerHTML = BROKERS.map(function (b) {
      return '<li><span><strong>' + b.name + '</strong> · ' + b.kind + '</span>' +
        '<a href="' + b.url + '" rel="noopener noreferrer" target="_blank">Official opt-out or privacy page</a></li>';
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
      return '<div class="score"><b>' + labelFor(item[1]) + '</b><span>' + item[0] + '</span></div>';
    }).join("");
  }

  function renderOffer(s) {
    var offer = primaryOffer(s.region);
    var root = document.getElementById("primary-offer");
    var commentId = offer.id;
    root.innerHTML =
      '<!-- AFFILIATE_PLACEHOLDER: ' + commentId + ' -->' +
      '<h2>' + offer.title + '</h2>' +
      '<p>' + offer.body + '</p>' +
      '<p class="actions"><a class="btn primary" rel="noopener noreferrer nofollow" href="' + offer.href + '" data-affiliate-placeholder="' + commentId + '">' + offer.cta + '</a></p>' +
      '<p class="affiliate-note">' + offer.note + '</p>';

    var stickyLink = document.getElementById("sticky-offer-link");
    var stickyLabel = document.getElementById("sticky-offer-label");
    if (stickyLink) {
      stickyLink.href = offer.href;
      stickyLink.setAttribute("data-affiliate-placeholder", commentId);
      stickyLink.textContent = offer.cta;
    }
    if (stickyLabel) {
      stickyLabel.textContent = commentId === "Optery"
        ? "Primary offer: Optery (official site until the affiliate link is added)."
        : "Primary offer: Incogni (official site until the affiliate link is added).";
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
    return "Based only on your answers, " + bits.join("; ") + ". This is an estimate of the kinds of databases that often have records — not a scan of the internet for your information, and not proof that a specific site has your data.";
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
    if (!form.reportValidity()) return;
    var s = compute();
    document.getElementById("result-summary").textContent = summaryText(s);
    renderScores(s);
    renderOffer(s);
    results.classList.add("is-open");
    if (sticky) sticky.classList.add("is-open");
    if (live) live.textContent = "Your checklist results are ready.";
    results.hidden = false;
    results.scrollIntoView({ behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  });

  var resetBtn = document.getElementById("reset-checklist");
  if (resetBtn) {
    resetBtn.addEventListener("click", function () {
      form.reset();
      results.classList.remove("is-open");
      results.hidden = true;
      if (sticky) sticky.classList.remove("is-open");
      if (live) live.textContent = "Checklist cleared. Answers were only in this browser.";
      form.scrollIntoView({ behavior: "auto", block: "start" });
    });
  }

  var downloadBtn = document.getElementById("download-checklist");
  if (downloadBtn) {
    downloadBtn.addEventListener("click", function () {
      downloadChecklist(compute());
    });
  }
})();
