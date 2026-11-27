/* InteractUp reimagined: progressive enhancement only. The page is complete without this file. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* 1. Initiative filters */
  var filters = $("#filters");
  var rows = $$("#init-table tbody tr");
  var count = $("#init-count");
  var names = { all: "all", speaking: "speaking & learning", social: "social & wellness", career: "career", startups: "startup" };
  if (filters && rows.length) {
    filters.hidden = false;
    filters.addEventListener("click", function (e) {
      var btn = e.target.closest("button[data-filter]");
      if (!btn) return;
      var f = btn.getAttribute("data-filter");
      $$("button[data-filter]", filters).forEach(function (b) { b.setAttribute("aria-pressed", String(b === btn)); });
      var shown = 0;
      rows.forEach(function (r) {
        var on = f === "all" || r.getAttribute("data-cat") === f;
        r.hidden = !on;
        if (on) shown++;
      });
      count.textContent = f === "all"
        ? "Showing all " + shown + " initiatives."
        : "Showing " + shown + " " + names[f] + " initiative" + (shown === 1 ? "" : "s") + ".";
    });
  }

  /* 2. Circle finder */
  var MATCH = {
    speaking: ["Fluency Sessions", "Weekend Active Showcases", "Theatre & Creative Arts"],
    branding: ["LinkedIn Personal Branding", "Mind Nutrients"],
    wellness: ["Connect Circle", "InteractUp Social"],
    casing: ["Mind Nutrients", "Weekend Active Showcases"],
    startup: ["Start-Up Group", "Blueprint Syndicate"]
  };
  var form = $("#finder-form");
  var result = $("#finder-result");
  if (form && result) {
    form.addEventListener("change", function () {
      var v = (form.querySelector("input[name=goal]:checked") || {}).value;
      if (!v) return;
      var list = MATCH[v].map(function (name) {
        var row = rows.filter(function (r) { return r.querySelector("th").textContent.trim() === name; })[0];
        var link = row ? row.querySelector("td:last-child a") : null;
        var cost = row ? row.querySelector(".cost").textContent.trim() : "";
        var cad = row ? row.querySelector("[data-label=Cadence]").textContent.trim() : "";
        var li = document.createElement("li");
        var strong = document.createElement("strong");
        strong.textContent = name;
        li.appendChild(strong);
        li.appendChild(document.createTextNode(": " + cad + ", " + cost.toLowerCase() + ". "));
        if (link) {
          var a = document.createElement("a");
          a.href = link.href; a.rel = "noopener";
          a.textContent = link.textContent.replace(/\s+/g, " ").trim();
          li.appendChild(a);
        }
        return li;
      });
      result.innerHTML = "";
      var p = document.createElement("p");
      p.className = "note"; p.innerHTML = "<strong>Suggested for you</strong>";
      var ol = document.createElement("ol");
      list.forEach(function (li) { ol.appendChild(li); });
      result.appendChild(p); result.appendChild(ol);
    });
  }

  /* 3. 30-second practice */
  var TOPICS = [
    "Why pineapple on pizza is a masterclass in corporate casing strategy",
    "How to explain LinkedIn personal branding to your traditional grandmother",
    "Should standard university degrees be replaced by startup casing chapter matches?",
    "Why making friends at a wellness lounge beats transactional professional networking",
    "How impromptu public speaking conquered my stage fear in less than 3 days",
    "The operations strategy behind running a viral virtual Gen-Z community hub",
    "Why soft skills and emotional wellness are the ultimate modern hard skills",
    "If you had to launch a startup with the peer sitting next to you, what would you co-create?",
    "Why CA/MBA students should dump transactional card-swapping for authentic wellness chapter circles",
    "How modern theatre and script-reading help builders overcome speaking anxiety"
  ];
  var draw = $("#draw"), start = $("#start"), topic = $("#topic"), clock = $("#clock"), bar = $("#bar"), live = $("#clock-live");
  var timer = null, left = 30, last = -1;
  function fmt(s) { return "0:" + (s < 10 ? "0" : "") + s; }
  function stop(msg) {
    clearInterval(timer); timer = null;
    start.textContent = "Start 30 s";
    if (msg) live.textContent = msg;
  }
  function reset() { left = 30; clock.textContent = fmt(30); bar.style.width = "0%"; }
  if (draw && start) {
    draw.addEventListener("click", function () {
      var i;
      do { i = Math.floor(Math.random() * TOPICS.length); } while (i === last && TOPICS.length > 1);
      last = i;
      if (timer) stop();
      reset();
      topic.textContent = TOPICS[i];
      start.disabled = false;
      start.focus();
    });
    start.addEventListener("click", function () {
      if (timer) { stop("Stopped at " + left + " seconds."); return; }
      if (left === 0) reset();
      start.textContent = "Stop";
      live.textContent = "Go. 30 seconds.";
      timer = setInterval(function () {
        left--;
        clock.textContent = fmt(left);
        bar.style.width = ((30 - left) / 30 * 100) + "%";
        if (left === 10) live.textContent = "10 seconds left.";
        if (left <= 0) { stop("Time. Well done."); clock.textContent = "0:00"; }
      }, 1000);
    });
  }

  /* 4. Immersion estimator and proposal link */
  var size = $("#est-size"), days = $("#est-days"), out = $("#est-out"), proposal = $("#proposal");
  var inr = new Intl.NumberFormat("en-IN", { style: "currency", currency: "INR", maximumFractionDigits: 0 });
  function estimate() {
    var n = Math.max(20, parseInt(size.value, 10) || 20);
    var d = parseInt(days.value, 10) || 2;
    out.textContent = inr.format(3000 * n * d);
    var msg = "Hi, we would like a proposal for the InteractUp University Immersion Programme. Cohort: " + n + " students, " + d + " days.";
    proposal.href = "https://wa.me/918383848516?text=" + encodeURIComponent(msg);
  }
  if (size && days && out) {
    size.addEventListener("input", estimate);
    days.addEventListener("change", estimate);
    $("#estimator").addEventListener("submit", function (e) { e.preventDefault(); });
    estimate();
  }
})();
