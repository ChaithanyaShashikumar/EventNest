// EventNest front-end helpers. Plain JS, no build step.
(function () {
  document.documentElement.classList.add("js");

  // 1. fade-in cards as they scroll into view
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }

  // 2. flash messages disappear on their own
  document.querySelectorAll(".nest-toast").forEach(function (t, i) {
    setTimeout(function () {
      t.classList.add("leaving");
      setTimeout(function () { t.remove(); }, 400);
    }, 4200 + i * 400);
  });

  // 3. confirm before destructive actions
  document.querySelectorAll("form[data-confirm]").forEach(function (f) {
    f.addEventListener("submit", function (e) {
      if (!window.confirm(f.dataset.confirm)) e.preventDefault();
    });
  });

  // 4. priority dropdown submits straight away
  document.querySelectorAll("select[data-autosubmit]").forEach(function (s) {
    s.addEventListener("change", function () { s.form.submit(); });
  });

  // 5. contribute box: toggle + quick amount buttons
  document.querySelectorAll("[data-toggle-contrib]").forEach(function (btn) {
    var form = btn.closest(".gift").querySelector(".contrib-form");
    var input = form.querySelector("input[name=amount]");
    var quick = form.querySelector(".quick-amounts");
    var remaining = parseInt(quick.dataset.remaining, 10) || 0;

    [500, 1000, 2000].filter(function (n) { return n < remaining; }).concat([remaining])
      .forEach(function (n, idx, arr) {
        var b = document.createElement("button");
        b.type = "button";
        b.textContent = idx === arr.length - 1 ? "Rest (₹" + n.toLocaleString("en-IN") + ")" : "₹" + n.toLocaleString("en-IN");
        b.addEventListener("click", function () { input.value = n; input.focus(); });
        quick.appendChild(b);
      });

    btn.addEventListener("click", function () {
      form.hidden = !form.hidden;
      if (!form.hidden) input.focus();
    });
  });

  // 6. wishlist filter chips
  var filterBar = document.querySelector("[data-filters]");
  if (filterBar) {
    filterBar.addEventListener("click", function (e) {
      var btn = e.target.closest("button[data-filter]");
      if (!btn) return;
      filterBar.querySelectorAll("button").forEach(function (b) { b.classList.remove("active"); });
      btn.classList.add("active");
      var want = btn.dataset.filter;
      document.querySelectorAll(".gifts-grid .gift").forEach(function (card) {
        card.classList.toggle("hidden-by-filter", want !== "all" && card.dataset.status !== want);
      });
    });
  }
})();
