/* InteractUp programme sheet: progressive enhancements only. All content is in the HTML. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var TEAM = "918383848516";

  /* Tabs: mark the section in view */
  var links = $$(".tabs a[href^='#']");
  if (links.length && "IntersectionObserver" in window) {
    var byId = {};
    links.forEach(function (a) { byId[a.getAttribute("href").slice(1)] = a; });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting && byId[en.target.id]) {
          links.forEach(function (a) { a.removeAttribute("aria-current"); });
          byId[en.target.id].setAttribute("aria-current", "true");
        }
      });
    }, { rootMargin: "-30% 0px -60% 0px" });
    Object.keys(byId).forEach(function (id) { var el = document.getElementById(id); if (el) io.observe(el); });
  }

  /* Radio-chip filters for a table */
  function filter(name, tableSel, attr, statusEl, noun) {
    var radios = $$("input[name=" + name + "]");
    var rows = $$(tableSel + " tbody tr");
    if (!radios.length || !rows.length) return;
    function apply() {
      var v = (radios.filter(function (r) { return r.checked; })[0] || {}).value || "all";
      var n = 0;
      rows.forEach(function (tr) {
        var show = v === "all" || (" " + tr.getAttribute(attr) + " ").indexOf(" " + v + " ") > -1;
        tr.hidden = !show; if (show) n++;
      });
      if (statusEl) statusEl.textContent = v === "all" ? "Showing all " + n + " " + noun + "." : "Showing " + n + " of " + rows.length + " " + noun + " for this priority.";
    }
    radios.forEach(function (r) { r.addEventListener("change", apply); });
    apply();
  }
  filter("prio", "#init-table", "data-tags", $("#init-status"), "initiatives");
  filter("cat", "#game-table", "data-cat", $("#game-status"), "games");

  /* Fig. 1: speaker booth */
  var TOPICS = ["Why pineapple on pizza is a masterclass in corporate casing strategy", "How to explain LinkedIn personal branding to your traditional grandmother", "Should standard university degrees be replaced by startup casing chapter matches?", "Why making friends at a wellness lounge beats transactional professional networking", "How impromptu public speaking conquered my stage fear in less than 3 days", "The operations strategy behind running a viral virtual Gen-Z community hub", "Why soft skills and emotional wellness are the ultimate modern hard skills", "If you had to launch a startup with the peer sitting next to you, what would you co-create?", "Why CA/MBA students should dump transactional card-swapping for authentic wellness chapter circles", "How modern theatre and script-reading help builders overcome speaking anxiety"];
  var draw = $("#draw"), start = $("#start"), reset = $("#reset"), topic = $("#topic"), clock = $("#clock"), hand = $("#hand"), live = $("#clock-live");
  if (draw && start) {
    var timer = null, left = 30, last = -1, t0 = 0;
    var fmt = function (s) { return "0:" + (s < 10 ? "0" : "") + s; };
    var paint = function () {
      clock.textContent = fmt(left);
      hand.style.transform = "rotate(" + ((30 - left) * 12) + "deg)";
    };
    var stop = function () { clearInterval(timer); timer = null; start.textContent = "Start 30 s"; };
    var tick = function () {
      left = Math.max(0, 30 - Math.floor((Date.now() - t0) / 1000));
      paint();
      if (left === 10 || (left <= 5 && left > 0)) live.textContent = left + " seconds left";
      if (left === 0) { stop(); live.textContent = "Time. Well done. Draw another topic when you are ready."; start.textContent = "Again"; }
    };
    draw.addEventListener("click", function () {
      var i; do { i = Math.floor(Math.random() * TOPICS.length); } while (i === last && TOPICS.length > 1);
      last = i; stop(); left = 30; paint();
      topic.textContent = TOPICS[i]; topic.classList.remove("empty");
      start.disabled = false; reset.disabled = false;
      live.textContent = "Your topic: " + TOPICS[i];
    });
    start.addEventListener("click", function () {
      if (timer) { stop(); live.textContent = "Paused at " + left + " seconds."; start.textContent = "Resume"; return; }
      if (left === 0) { left = 30; paint(); }
      t0 = Date.now() - (30 - left) * 1000;
      timer = setInterval(tick, 200); start.textContent = "Pause"; live.textContent = "Clock started. Speak now.";
    });
    reset.addEventListener("click", function () { stop(); left = 30; paint(); live.textContent = "Clock reset to 30 seconds."; });
  }

  /* Fig. 2: streak ladder */
  var LV = ["Bronze 2", "Bronze 1", "Silver 2", "Silver 1", "Gold 2", "Gold 1"];
  var win = $("#win"), lose = $("#lose"), lreset = $("#lreset"), log = $("#log");
  if (win && log) {
    var lvl = -1, streak = 0, paused = false;
    var name = function () { return lvl < 0 ? "Newcomer" : LV[lvl]; };
    var render = function (msg) {
      $$("#ladder .lv").forEach(function (g) {
        var on = +g.getAttribute("data-i") === lvl;
        g.classList.toggle("on", on); g.classList.toggle("paused-from", on && paused);
      });
      $("#ladder .pz").classList.toggle("on", paused);
      log.textContent = msg + " Level: " + name() + ". Streak: " + streak + (paused ? ". Paused." : ".");
    };
    win.addEventListener("click", function () {
      if (paused) { paused = false; streak = 1; render("Win. Level " + name() + " reclaimed."); return; }
      streak++;
      if (lvl < LV.length - 1) { lvl++; render("Win. Promoted."); } else render("Win. Already at the top level.");
    });
    lose.addEventListener("click", function () {
      streak = 0;
      if (lvl >= 0) { paused = true; render("Loss. Streak reset, level kept."); } else render("Loss. Still a Newcomer; nothing lost.");
    });
    lreset.addEventListener("click", function () { lvl = -1; streak = 0; paused = false; render("Reset."); });
    render("Ready.");
  }

  /* Estimator */
  var es = $("#e-students"), ed = $("#e-days");
  if (es && ed) {
    var inr = function (n) { return "\u20b9" + n.toLocaleString("en-IN"); };
    var calc = function () {
      var s = +es.value, d = +ed.value;
      $("#e-students-out").textContent = s; $("#e-days-out").textContent = d;
      $("#e-per").textContent = inr(3000 * d); $("#e-total").textContent = inr(3000 * d * s);
      var ps = $("#p-size"), pd = $("#p-days"); if (ps) ps.value = s; if (pd) pd.value = d;
    };
    es.addEventListener("input", calc); ed.addEventListener("input", calc); calc();
  }

  /* WhatsApp hand-off forms */
  function check(input, msg, test) {
    var err = document.getElementById(input.id + "-err");
    var bad = test ? !test(input.value.trim()) : false;
    input.setAttribute("aria-invalid", bad ? "true" : "false");
    if (err) err.textContent = bad ? msg : "";
    return !bad;
  }
  var emailOk = function (v) { return v === "" || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v); };
  function handoff(form, build, validate, copyBtn, status) {
    if (!form) return;
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var bad = validate();
      if (bad) { bad.focus(); status.textContent = "Please fix the highlighted field."; return; }
      var url = "https://wa.me/" + TEAM + "?text=" + encodeURIComponent(build());
      status.textContent = "Opening WhatsApp in a new tab. If nothing opens, use Copy.";
      window.open(url, "_blank", "noopener");
    });
    copyBtn.addEventListener("click", function () {
      var bad = validate(); if (bad) { bad.focus(); status.textContent = "Please fix the highlighted field."; return; }
      var text = build();
      var done = function () { status.textContent = "Copied. Paste it into WhatsApp to +91 83838 48516."; };
      if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, function () { status.textContent = text; });
      else status.textContent = text;
    });
  }
  var c = $("#contact");
  if (c) handoff(c, function () {
    var em = $("#c-email").value.trim();
    return "Hi InteractUp, this is " + $("#c-name").value.trim() + (em ? " (" + em + ")" : "") + ".\nAbout: " + $("#c-topic").value + "\n\n" + $("#c-msg").value.trim();
  }, function () {
    var ok1 = check($("#c-name"), "Please enter your name.", function (v) { return v.length > 0; });
    var ok2 = check($("#c-email"), "That email address looks incomplete.", emailOk);
    var ok3 = check($("#c-msg"), "Please write a message.", function (v) { return v.length > 0; });
    return !ok1 ? $("#c-name") : !ok2 ? $("#c-email") : !ok3 ? $("#c-msg") : null;
  }, $("#c-copy"), $("#c-status"));

  var p = $("#proposal-form");
  if (p) handoff(p, function () {
    return "Hi, we would like a proposal for the InteractUp University Immersion Programme.\n" +
      "Institution: " + $("#p-uni").value.trim() + "\nCoordinator: " + $("#p-name").value.trim() +
      "\nEmail: " + $("#p-email").value.trim() + ($("#p-phone").value.trim() ? "\nPhone: " + $("#p-phone").value.trim() : "") +
      "\nCohort size: " + $("#p-size").value + " students\nDays: " + $("#p-days").value +
      ($("#p-month").value.trim() ? "\nPreferred month: " + $("#p-month").value.trim() : "");
  }, function () {
    var a = check($("#p-uni"), "Please enter the institution.", function (v) { return v.length > 0; });
    var b = check($("#p-name"), "Please enter a contact name.", function (v) { return v.length > 0; });
    var d = check($("#p-email"), "Please enter a valid email.", function (v) { return v.length > 0 && emailOk(v); });
    return !a ? $("#p-uni") : !b ? $("#p-name") : !d ? $("#p-email") : null;
  }, $("#p-copy"), $("#p-status"));

  /* Day tabs (roving tabindex, arrow keys) */
  var tabs = $$(".days [role=tab]");
  function sel(t) {
    tabs.forEach(function (x) {
      var on = x === t; x.setAttribute("aria-selected", on); x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute("aria-controls")).hidden = !on;
    });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener("click", function () { sel(t); });
    t.addEventListener("keydown", function (ev) {
      var k = ev.key, j = k === "ArrowRight" ? i + 1 : k === "ArrowLeft" ? i - 1 : k === "Home" ? 0 : k === "End" ? tabs.length - 1 : null;
      if (j === null) return; ev.preventDefault(); var n = tabs[(j + tabs.length) % tabs.length]; sel(n); n.focus();
    });
  });
})();
