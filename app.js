/* 1Above Security healthcare UI mockups — shared interactions (no external requests) */
(function () {
  "use strict";

  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };
  var params = new URLSearchParams(window.location.search);

  /* ---------- Toasts ---------- */
  function toast(message, kind) {
    var region = $(".toast-region");
    if (!region) {
      region = document.createElement("div");
      region.className = "toast-region";
      region.setAttribute("role", "status");
      region.setAttribute("aria-live", "polite");
      document.body.appendChild(region);
    }
    var el = document.createElement("div");
    el.className = "toast";
    el.innerHTML = '<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/></svg><span></span>';
    el.querySelector("span").textContent = message;
    if (kind === "error") el.querySelector(".icon").style.color = "var(--danger)";
    region.appendChild(el);
    window.setTimeout(function () { el.remove(); }, 3600);
  }
  window.showToast = toast;

  /* ---------- Copy ---------- */
  document.addEventListener("click", function (e) {
    var btn = e.target.closest("[data-copy]");
    if (!btn) return;
    var text = btn.getAttribute("data-copy");
    if (!text) {
      var scope = btn.closest("[data-copy-scope]");
      var input = scope && scope.querySelector("input, .url-value");
      text = input ? (input.value || input.textContent) : "";
    }
    if (navigator.clipboard && text) {
      navigator.clipboard.writeText(text).catch(function () {});
    }
    toast("Copied");
  });

  /* ---------- Mobile sidebar ---------- */
  var navToggle = $("[data-nav-toggle]");
  var scrim = $("[data-nav-scrim]");
  function closeNav() {
    document.body.classList.remove("nav-open");
    if (scrim) scrim.hidden = true;
    if (navToggle) navToggle.setAttribute("aria-expanded", "false");
  }
  if (navToggle) {
    navToggle.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      if (scrim) scrim.hidden = !open;
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }
  if (scrim) scrim.addEventListener("click", closeNav);

  /* ---------- Stub links ---------- */
  document.addEventListener("click", function (e) {
    var stub = e.target.closest("[data-stub]");
    if (stub) {
      e.preventDefault();
      toast("Not part of this mockup");
      closeNav();
    }
    var t = e.target.closest("[data-toast]");
    if (t) {
      e.preventDefault();
      toast(t.getAttribute("data-toast"));
    }
  });

  /* ---------- Switches ---------- */
  $$(".switch").forEach(function (sw) {
    sw.addEventListener("click", function () {
      if (sw.disabled) return;
      var next = sw.getAttribute("aria-checked") !== "true";
      sw.setAttribute("aria-checked", next ? "true" : "false");
      var msg = sw.getAttribute("data-switch-toast");
      if (msg) toast(msg + (next ? " on" : " off"));
    });
  });

  /* ---------- Tabs ---------- */
  $$('[data-panel-group]').forEach(function (p) {
    p.setAttribute('role', 'tabpanel');
    var g = p.getAttribute('data-panel-group');
    var v = p.getAttribute('data-panel');
    p.id = 'panel-' + g + '-' + v;
    var btn = $('[data-tab-group="' + g + '"][data-tab="' + v + '"]');
    if (btn) {
      btn.id = btn.id || ('tab-' + g + '-' + v);
      btn.setAttribute('aria-controls', p.id);
      p.setAttribute('aria-labelledby', btn.id);
    }
  });
  function activateTab(btn, opts) {
    opts = opts || {};
    var group = btn.getAttribute("data-tab-group") || "default";
    var value = btn.getAttribute("data-tab");
    $$('[data-tab-group="' + group + '"]').forEach(function (b) {
      b.setAttribute("aria-selected", b === btn ? "true" : "false");
      b.tabIndex = b === btn ? 0 : -1;
    });
    $$('[data-panel-group="' + group + '"]').forEach(function (p) {
      p.hidden = p.getAttribute("data-panel") !== value;
    });
    if (!opts.silent && group !== "fview" && group !== "chart" && group !== "ev") {
      try {
        var u = new URL(window.location.href);
        u.searchParams.set("tab", value);
        window.history.replaceState({}, "", u.toString());
      } catch (err) {}
    }
  }
  $$("[data-tab]").forEach(function (btn) {
    btn.addEventListener("click", function () { activateTab(btn); });
    btn.addEventListener("keydown", function (e) {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft" && e.key !== "Home" && e.key !== "End") return;
      var group = btn.getAttribute("data-tab-group") || "default";
      var list = $$('[data-tab-group="' + group + '"]');
      var i = list.indexOf(btn);
      if (e.key === "ArrowRight") i = (i + 1) % list.length;
      if (e.key === "ArrowLeft") i = (i - 1 + list.length) % list.length;
      if (e.key === "Home") i = 0;
      if (e.key === "End") i = list.length - 1;
      e.preventDefault();
      list[i].focus();
      activateTab(list[i]);
    });
  });
  (function () {
    var fromUrl = params.get("tab");
    var handledGroups = {};
    $$("[data-tab]").forEach(function (btn) {
      var group = btn.getAttribute("data-tab-group") || "default";
      if (handledGroups[group]) return;
      var want = fromUrl;
      if (group === "settings" && !want) want = "general";
      if (group === "api" && !want) want = "tokens";
      if (group === "kb" && !want) want = "custom";
      if (group === "sc" && !want) want = "risks";
      if (group === "chart" && !want) want = "all";
      if (group === "fview" && !want) want = "list";
      if (!want) return;
      var target = btn.getAttribute("data-tab") === want ? btn : null;
      if (target) {
        handledGroups[group] = true;
        activateTab(target, { silent: true });
      }
    });
  })();

  /* ---------- Dialogs ---------- */
  function openDialog(id) {
    var d = document.getElementById(id);
    if (d && typeof d.showModal === "function" && !d.open) d.showModal();
  }
  document.addEventListener("click", function (e) {
    var open = e.target.closest("[data-dialog-open]");
    if (open) {
      e.preventDefault();
      openDialog(open.getAttribute("data-dialog-open"));
      return;
    }
    var close = e.target.closest("[data-dialog-close]");
    if (close) {
      var dlg = close.closest("dialog");
      if (dlg) dlg.close();
    }
  });
  $$("dialog.dialog, dialog.palette").forEach(function (d) {
    d.addEventListener("click", function (e) {
      if (e.target === d) d.close();
    });
  });
  if (params.get("dialog")) openDialog(params.get("dialog"));

  /* ---------- Command palette ---------- */
  var palette = document.getElementById("palette");
  function openPalette() {
    if (!palette) return;
    if (!palette.open) palette.showModal();
    var input = palette.querySelector("input");
    if (input) { input.value = ""; filterPalette(""); input.focus(); }
  }
  function filterPalette(q) {
    if (!palette) return;
    q = (q || "").trim().toLowerCase();
    var items = $$(".palette-item", palette);
    var first = null;
    items.forEach(function (it) {
      var match = !q || it.textContent.toLowerCase().indexOf(q) !== -1 || (it.getAttribute("data-keywords") || "").toLowerCase().indexOf(q) !== -1;
      it.hidden = !match;
      it.classList.remove("active");
      if (match && !first) first = it;
    });
    if (first) first.classList.add("active");
    $$(".palette-group", palette).forEach(function (g) {
      var any = $$(".palette-item", g.parentNode).filter(function (x) { return x.previousElementSibling === g || true; });
      var next = g.nextElementSibling;
      var visible = false;
      while (next && !next.classList.contains("palette-group")) {
        if (next.classList.contains("palette-item") && !next.hidden) visible = true;
        next = next.nextElementSibling;
      }
      g.hidden = !visible;
    });
  }
  $$("[data-open-palette]").forEach(function (b) {
    b.addEventListener("click", function (e) { e.preventDefault(); openPalette(); });
  });
  document.addEventListener("keydown", function (e) {
    if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
      e.preventDefault();
      if (palette && palette.open) palette.close(); else openPalette();
    }
    if (e.key === "Escape") closeNav();
    if (palette && palette.open) {
      var items = $$(".palette-item", palette).filter(function (x) { return !x.hidden; });
      if (!items.length) return;
      var idx = items.findIndex(function (x) { return x.classList.contains("active"); });
      if (e.key === "ArrowDown") { e.preventDefault(); items.forEach(function (x) { x.classList.remove("active"); }); items[(idx + 1) % items.length].classList.add("active"); items[(idx + 1) % items.length].scrollIntoView({ block: "nearest" }); }
      if (e.key === "ArrowUp") { e.preventDefault(); items.forEach(function (x) { x.classList.remove("active"); }); items[(idx - 1 + items.length) % items.length].classList.add("active"); items[(idx - 1 + items.length) % items.length].scrollIntoView({ block: "nearest" }); }
      if (e.key === "Enter") {
        var active = items.find(function (x) { return x.classList.contains("active"); });
        if (active) { e.preventDefault(); var href = active.getAttribute("data-href"); if (href) window.location.href = href; else { palette.close(); var dlgId = active.getAttribute("data-open-dialog"); if (dlgId) openDialog(dlgId); } }
      }
    }
  });
  if (palette) {
    var pin = palette.querySelector("input");
    if (pin) pin.addEventListener("input", function () { filterPalette(pin.value); });
    $$(".palette-item", palette).forEach(function (it) {
      it.addEventListener("click", function () {
        var href = it.getAttribute("data-href");
        if (href) { window.location.href = href; return; }
        var dlgId = it.getAttribute("data-open-dialog");
        palette.close();
        if (dlgId) openDialog(dlgId);
      });
      it.addEventListener("mousemove", function () {
        $$(".palette-item", palette).forEach(function (x) { x.classList.remove("active"); });
        it.classList.add("active");
      });
    });
  }
  if (params.get("palette") === "1") openPalette();

  /* ---------- Home composer ---------- */
  var composer = $("[data-composer]");
  if (composer) {
    var ta = composer.querySelector("textarea");
    var send = composer.querySelector(".send-btn");
    var sync = function () {
      if (!ta || !send) return;
      var ready = ta.value.trim().length > 0;
      send.classList.toggle("ready", ready);
      send.disabled = !ready;
    };
    if (ta) ta.addEventListener("input", sync);
    sync();
    composer.addEventListener("submit", function (e) {
      e.preventDefault();
      if (ta && ta.value.trim()) window.location.href = "assessment-wizard.html";
    });
    var attach = $("[data-attach]", composer);
    if (attach) attach.addEventListener("click", function () {
      var tags = $(".composer-tags", composer);
      if (!tags) return;
      if (tags.hidden) { tags.hidden = false; tags.querySelector(".chip").focus(); } else { tags.hidden = true; }
    });
  }

  /* ---------- Wizard steps ---------- */
  var wiz = $("[data-wizard]");
  if (wiz) {
    var stepBtns = $$("[data-step]", wiz);
    var stepPanels = $$("[data-step-panel]", wiz);
    var total = stepPanels.length;
    var current = 1;
    var nextBtn = $("[data-wizard-next]", wiz);
    var backBtn = $("[data-wizard-back]", wiz);
    var launch = $("[data-wizard-launch]", wiz);
    function showStep(n) {
      n = Math.max(1, Math.min(total, n));
      current = n;
      stepBtns.forEach(function (b) {
        var s = Number(b.getAttribute("data-step"));
        if (s === n) b.setAttribute("aria-current", "step"); else b.removeAttribute("aria-current");
        b.classList.toggle("done", s < n);
      });
      stepPanels.forEach(function (p) { p.hidden = Number(p.getAttribute("data-step-panel")) !== n; });
      if (nextBtn) nextBtn.hidden = n === total;
      if (launch) launch.hidden = n !== total;
      if (backBtn) backBtn.disabled = n === 1;
      try {
        var u = new URL(window.location.href);
        u.searchParams.set("step", String(n));
        window.history.replaceState({}, "", u.toString());
      } catch (err) {}
    }
    stepBtns.forEach(function (b) {
      b.addEventListener("click", function () { showStep(Number(b.getAttribute("data-step"))); });
    });
    if (nextBtn) nextBtn.addEventListener("click", function () { showStep(current + 1); });
    if (backBtn) backBtn.addEventListener("click", function () { showStep(current - 1); });
    var startStep = Number(params.get("step") || 1);
    showStep(isNaN(startStep) ? 1 : startStep);
    var copyPrompt = $("[data-copy-prompt]");
    if (copyPrompt) copyPrompt.addEventListener("click", function () {
      if (navigator.clipboard) navigator.clipboard.writeText("Set up a 1Above assessment draft for portal.northstar.example using the MCP server. Do not launch.").catch(function () {});
      toast("MCP prompt copied");
    });
  }

  /* ---------- Live assessment ---------- */
  $$("[data-approval]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var banner = btn.closest(".approval");
      var decision = btn.getAttribute("data-approval");
      if (banner) banner.hidden = true;
      toast(decision === "approve" ? "Approved · replay queued" : "Denied · agent stopped");
    });
  });
  var steerForm = $("[data-steer-form]");
  if (steerForm) {
    steerForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var input = steerForm.querySelector("input");
      var list = $("[data-transcript]");
      var val = input.value.trim();
      if (!val || !list) return;
      var entry = document.createElement("div");
      entry.className = "t-entry";
      entry.innerHTML = '<div class="t-avatar"><svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H8l-4 4V5a2 2 0 0 1 2-2h13a2 2 0 0 1 2 2v10Z"/></svg></div><div class="t-main"><div class="t-head"><span class="t-agent">You</span><span class="t-time">now</span></div><p class="t-text"></p></div>';
      entry.querySelector(".t-text").textContent = val;
      list.appendChild(entry);
      input.value = "";
      toast("Message sent");
      entry.scrollIntoView({ block: "nearest" });
    });
  }

  /* ---------- Findings list ---------- */
  var findingsRoot = $("[data-findings]");
  if (findingsRoot) {
    var rows = $$("tbody tr[data-fstatus]", findingsRoot);
    var statusBtns = $$("[data-fstatus-filter]", findingsRoot);
    var sevSel = $("[data-filter-severity]", findingsRoot);
    var typeSel = $("[data-filter-type]", findingsRoot);
    var envSel = $("[data-filter-env]", findingsRoot);
    var searchInput = $("[data-findings-search]", findingsRoot);
    var activeStatus = "all";
    var emptyRow = $(".empty-row", findingsRoot);
    function applyFilters() {
      var sev = sevSel ? sevSel.value : "";
      var type = typeSel ? typeSel.value : "";
      var env = envSel ? envSel.value : "";
      var q = searchInput ? searchInput.value.trim().toLowerCase() : "";
      var visible = 0;
      rows.forEach(function (r) {
        var ok = (activeStatus === "all" || r.getAttribute("data-fstatus") === activeStatus)
          && (!sev || r.getAttribute("data-severity") === sev)
          && (!type || r.getAttribute("data-type") === type)
          && (!env || r.getAttribute("data-env") === env)
          && (!q || (r.getAttribute("data-text") || "").toLowerCase().indexOf(q) !== -1);
        r.hidden = !ok;
        if (ok) visible += 1;
      });
      if (emptyRow) emptyRow.hidden = visible > 0;
    }
    statusBtns.forEach(function (b) {
      b.addEventListener("click", function () {
        activeStatus = b.getAttribute("data-fstatus-filter");
        statusBtns.forEach(function (x) { x.setAttribute("aria-selected", x === b ? "true" : "false"); });
        applyFilters();
      });
    });
    [sevSel, typeSel, envSel].forEach(function (s) { if (s) s.addEventListener("change", applyFilters); });
    if (searchInput) searchInput.addEventListener("input", applyFilters);
    $$("[data-clear-filters]", findingsRoot).forEach(function (b) {
      b.addEventListener("click", function () {
        activeStatus = "all";
        statusBtns.forEach(function (x) { x.setAttribute("aria-selected", x.getAttribute("data-fstatus-filter") === "all" ? "true" : "false"); });
        if (sevSel) sevSel.value = "";
        if (typeSel) typeSel.value = "";
        if (envSel) envSel.value = "";
        if (searchInput) searchInput.value = "";
        applyFilters();
      });
    });
    var toolbar = $("[data-findings-toolbar]", findingsRoot);
    var bulk = $("[data-findings-bulk]", findingsRoot);
    var bulkCount = $("[data-bulk-count]", findingsRoot);
    var checkAll = $("[data-check-all]", findingsRoot);
    function syncSelection() {
      var checks = $$(".row-check", findingsRoot).filter(function (c) { return !c.closest("tr").hidden && !c.closest(".board"); });
      var selected = checks.filter(function (c) { return c.checked; });
      if (bulkCount) bulkCount.textContent = String(selected.length);
      if (toolbar) toolbar.hidden = selected.length > 0;
      if (bulk) bulk.hidden = selected.length === 0;
      if (checkAll) {
        checkAll.checked = checks.length > 0 && selected.length === checks.length;
        checkAll.indeterminate = selected.length > 0 && selected.length < checks.length;
      }
      rows.forEach(function (r) {
        var c = r.querySelector(".row-check");
        r.classList.toggle("is-selected", !!(c && c.checked));
      });
    }
    $$(".row-check", findingsRoot).forEach(function (c) {
      c.addEventListener("change", syncSelection);
    });
    if (checkAll) checkAll.addEventListener("change", function () {
      $$("tbody tr[data-fstatus] .row-check", findingsRoot).forEach(function (c) {
        if (!c.closest("tr").hidden) c.checked = checkAll.checked;
      });
      syncSelection();
    });
    $$("[data-bulk-action]", findingsRoot).forEach(function (b) {
      b.addEventListener("click", function () {
        toast(b.getAttribute("data-bulk-action") + " · " + (bulkCount ? bulkCount.textContent : "0") + " selected");
        $$(".row-check", findingsRoot).forEach(function (c) { c.checked = false; });
        syncSelection();
      });
    });
    $$("[data-bulk-clear]", findingsRoot).forEach(function (b) {
      b.addEventListener("click", function () {
        $$(".row-check", findingsRoot).forEach(function (c) { c.checked = false; });
        syncSelection();
      });
    });
    syncSelection();
  }

  /* ---------- Token dialog scopes ---------- */
  var scopeRoot = $("[data-scope-root]");
  if (scopeRoot) {
    var boxes = $$(".scope-check", scopeRoot);
    var counter = $("[data-scope-count]", scopeRoot);
    function syncScopes() {
      var n = boxes.filter(function (b) { return b.checked; }).length;
      if (counter) counter.textContent = n + " of " + boxes.length + " selected";
    }
    boxes.forEach(function (b) { b.addEventListener("change", syncScopes); });
    $$("[data-scope-set]", scopeRoot).forEach(function (b) {
      b.addEventListener("click", function () {
        var mode = b.getAttribute("data-scope-set");
        boxes.forEach(function (box) {
          if (mode === "all") box.checked = true;
          else if (mode === "none") box.checked = false;
          else box.checked = box.getAttribute("data-default") === "1";
        });
        syncScopes();
      });
    });
    syncScopes();
    var createBtn = $("[data-create-token]", scopeRoot);
    if (createBtn) createBtn.addEventListener("click", function () {
      var form = $("[data-token-form]", scopeRoot);
      var secret = $("[data-token-secret]", scopeRoot);
      var foot = $("[data-token-foot]", scopeRoot);
      if (form) form.hidden = true;
      if (secret) secret.hidden = false;
      if (foot) foot.hidden = false;
      if (createBtn) createBtn.hidden = true;
    });
    var doneBtn = $("[data-token-done]", scopeRoot);
    if (doneBtn) doneBtn.addEventListener("click", function () {
      var dlg = doneBtn.closest("dialog");
      if (dlg) dlg.close();
    });
  }

  /* ---------- Vendor terms ---------- */
  var termsCheck = $("[data-terms-check]");
  var termsSubmit = $("[data-terms-submit]");
  if (termsCheck && termsSubmit) {
    var syncTerms = function () { termsSubmit.disabled = !termsCheck.checked; };
    termsCheck.addEventListener("change", syncTerms);
    syncTerms();
  }

  /* ---------- Modal form submits (demo) ---------- */
  document.addEventListener("submit", function (e) {
    var form = e.target.closest("[data-demo-form]");
    if (!form) return;
    e.preventDefault();
    var dlg = form.closest("dialog");
    if (dlg) dlg.close();
    toast(form.getAttribute("data-demo-form") || "Saved");
  });

  /* ---------- Invite / add knowledge live enable ---------- */
  $$("[data-require-input]").forEach(function (btn) {
    var sel = btn.getAttribute("data-require-input");
    var field = sel ? $(sel) : null;
    if (!field) return;
    var sync = function () { btn.disabled = field.value.trim().length === 0; };
    field.addEventListener("input", sync);
    sync();
  });
})();
