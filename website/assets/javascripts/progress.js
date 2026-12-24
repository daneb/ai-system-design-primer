// Reading progress, kept in this browser only (localStorage); nothing is sent anywhere.
//
// Stored under KEY as {version: 1, done: {"3.4": "2026-12-24", "dd:3.4": "2026-12-24"}, last: "3.4"}.
// Keys are section ids, not URLs, so renaming a page keeps a reader's progress; "dd:" marks a deep
// dive. website/hooks.py supplies the page's id (.asdp-progress) and the section list on the home page.
(function () {
  // Every project site on the same github.io account shares one localStorage: keep the prefix.
  var KEY = "ai-system-design-primer:progress";
  var ID = /^(dd:)?\d+(\.\d+)?$/;
  var DATE = /^\d{4}-\d{2}-\d{2}$/;

  function clean(raw) {
    var state = { version: 1, done: {}, last: null };
    if (!raw || typeof raw !== "object" || raw.version !== 1) return state;
    Object.keys(raw.done || {}).forEach(function (id) {
      if (ID.test(id) && DATE.test(raw.done[id])) state.done[id] = raw.done[id];
    });
    if (typeof raw.last === "string" && ID.test(raw.last)) state.last = raw.last;
    return state;
  }

  function load() {
    try { return clean(JSON.parse(localStorage.getItem(KEY))); } catch (e) { return clean(null); }
  }

  // Re-read before every write, so two open tabs don't overwrite each other.
  function update(change) {
    var state = load();
    change(state);
    try {
      localStorage.setItem(KEY, JSON.stringify(state));
      return true;
    } catch (e) { return false; }
  }

  function storageWorks() {
    try {
      localStorage.setItem(KEY + ":test", "1");
      localStorage.removeItem(KEY + ":test");
      return true;
    } catch (e) { return false; }
  }

  function today() {
    var d = new Date();
    var pad = function (n) { return String(n).padStart(2, "0"); };
    return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate());
  }

  function fmt(date) {
    var p = date.split("-");
    return new Date(+p[0], p[1] - 1, +p[2]).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" });
  }

  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text) node.textContent = text;
    return node;
  }

  function button(text, onClick) {
    var b = el("button", "md-button asdp-progress__button", text);
    b.type = "button";
    b.addEventListener("click", onClick);
    return b;
  }

  // The progress key a link points at, or null: docs/3-components/3.4-x.html is "3.4".
  function linkId(a) {
    if (a.hash) return null;
    var m = a.pathname.match(/\/docs\/([^/]+)\/(\d+(?:\.\d+)?)-[^/]*\.html$/);
    return m && (m[1] === "deep-dives" ? "dd:" : "") + m[2];
  }

  function drawTicks(state) {
    document.querySelectorAll(".md-nav--primary a.md-nav__link, .asdp-part a").forEach(function (a) {
      var id = linkId(a);
      var done = Boolean(id && state.done[id]);
      var tick = a.querySelector(".asdp-tick");
      if (done && !tick) {
        tick = el("span", "asdp-tick", "✓");
        tick.setAttribute("role", "img");
        tick.setAttribute("aria-label", "completed");
        a.appendChild(tick);
      } else if (!done && tick) {
        tick.remove();
      }
    });
  }

  // --- The "Mark as complete" control at the end of a primer page or deep dive --------------------

  function pageControl(box, redraw) {
    var id = box.dataset.id;
    var toggle = button("", function () {
      var saved = update(function (state) {
        if (state.done[id]) delete state.done[id]; else state.done[id] = today();
      });
      redraw();
      if (!saved) note.textContent = "Your browser didn't save this. Its storage may be full or blocked.";
    });
    var again = button("Mark as re-read", function () {
      update(function (state) { state.done[id] = today(); });
      redraw();
      toggle.focus();
    });
    var note = el("span", "asdp-progress__note");
    note.setAttribute("role", "status");
    box.append(toggle, again, note);
    box.hidden = false;
    update(function (state) { state.last = id; });

    return function (state) {
      var date = state.done[id];
      var stale = Boolean(date && box.dataset.verified > date);
      toggle.textContent = date ? "✓ Completed" : "Mark as complete";
      toggle.setAttribute("aria-pressed", date ? "true" : "false");
      toggle.title = date ? "Click to mark as not complete" : "";
      again.hidden = !stale;
      note.textContent = !date ? "Saved in this browser only."
        : stale ? "You completed this on " + fmt(date) + ". It was re-verified on " + fmt(box.dataset.verified) + "."
        : "Completed on " + fmt(date) + ".";
    };
  }

  // --- The summary on the home page ---------------------------------------------------------------

  function nextUp(sections, state) {
    var last = state.last;
    if (!last) return null;
    var id = last.replace("dd:", "");
    var at = sections.findIndex(function (s) { return s.id === id; });
    if (at < 0) return null;
    if (!state.done[last]) {
      var s = sections[at];
      if (last === id) return { title: s.title, href: s.href };
      if (s.dive) return { title: s.title + ": deep dive", href: s.dive };
    }
    // The last page is finished: the next unfinished section, wrapping round to any skipped earlier.
    return sections.slice(at).concat(sections.slice(0, at)).find(function (s) { return !state.done[s.id]; }) || null;
  }

  function homePanel(sections, redraw) {
    var dives = sections.filter(function (s) { return s.dive; });
    var panel = el("section", "asdp-summary");
    panel.setAttribute("aria-label", "Your progress");
    var head = el("p", "asdp-summary__head");
    var bar = el("progress", "asdp-summary__bar");
    bar.max = sections.length;
    bar.setAttribute("aria-label", "Sections completed");
    var detail = el("p", "asdp-summary__detail");
    var go = el("a", "md-button md-button--primary asdp-summary__go");
    var message = el("p", "asdp-summary__detail");
    message.setAttribute("role", "status");

    var file = el("input");
    file.type = "file";
    file.accept = "application/json,.json";
    file.hidden = true;
    file.addEventListener("change", function () {
      var chosen = file.files[0];
      file.value = "";
      if (!chosen) return;
      chosen.text().then(function (text) {
        var incoming;
        try { incoming = JSON.parse(text); } catch (e) { incoming = null; }
        if (!incoming || incoming.version !== 1 || !incoming.done || typeof incoming.done !== "object") {
          message.textContent = "That file isn't a progress export from this site. Nothing was changed.";
          return;
        }
        incoming = clean(incoming);
        // Merge, keeping the later date, so importing never loses progress.
        var saved = update(function (state) {
          Object.keys(incoming.done).forEach(function (id) {
            if (!state.done[id] || incoming.done[id] > state.done[id]) state.done[id] = incoming.done[id];
          });
          state.last = state.last || incoming.last;
        });
        redraw();
        message.textContent = saved ? "Progress imported and merged with what was here."
          : "Your browser didn't save the import. Its storage may be full or blocked.";
      }, function () { message.textContent = "That file couldn't be read. Nothing was changed."; });
    });

    var actions = el("div", "asdp-summary__actions");
    var exportButton = button("Export", function () {
      var url = URL.createObjectURL(new Blob([JSON.stringify(load(), null, 2)], { type: "application/json" }));
      var a = el("a");
      a.href = url;
      a.download = "ai-system-design-primer-progress.json";
      a.click();
      setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
    });
    var resetButton = button("Reset", function () {
      if (!window.confirm("Clear all your progress in this browser? This can't be undone. Export first to keep a copy.")) return;
      try { localStorage.removeItem(KEY); } catch (e) { /* redraw shows what is still stored */ }
      redraw();
      message.textContent = "Progress cleared.";
    });
    actions.append(exportButton, button("Import", function () { file.click(); }), resetButton, file);
    panel.append(head, bar, detail, go, actions, message);
    document.querySelector(".asdp-hero").after(panel);

    return function (state) {
      var isDone = function (s) { return state.done[s.id]; };
      var n = sections.filter(isDone).length;
      var deep = dives.filter(function (s) { return state.done["dd:" + s.id]; }).length;
      var stale = sections.filter(function (s) { return isDone(s) && s.verified > state.done[s.id]; }).length;
      head.textContent = n === sections.length ? "You've completed every section"
        : n + " of " + sections.length + " sections completed";
      bar.value = n;
      detail.textContent = "Optional deep dives: " + deep + " of " + dives.length + "."
        + (stale ? " " + stale + (stale === 1 ? " completed section has" : " completed sections have") + " been re-verified since you read " + (stale === 1 ? "it." : "them.") : "")
        + " Saved in this browser only; export it to move to another.";
      var next = nextUp(sections, state);
      go.hidden = !next;
      if (next) {
        go.textContent = "Continue: " + next.title;
        go.href = next.href;
      }
      var empty = !Object.keys(state.done).length;
      exportButton.disabled = empty;
      resetButton.disabled = empty && !state.last;

      document.querySelectorAll(".asdp-part").forEach(function (part) {
        var ids = Array.prototype.map.call(part.querySelectorAll("a"), linkId).filter(Boolean);
        var got = ids.filter(function (id) { return state.done[id]; }).length;
        part.querySelector(".asdp-part__count").textContent = got ? got + " of " + ids.length : String(ids.length);
      });
    };
  }

  document.addEventListener("DOMContentLoaded", function () {
    if (!storageWorks()) return;
    var views = [drawTicks];
    var redraw = function () {
      var state = load();
      views.forEach(function (draw) { draw(state); });
    };
    var box = document.querySelector(".asdp-progress");
    var data = document.getElementById("asdp-sections");
    if (box) views.push(pageControl(box, redraw));
    if (data) views.push(homePanel(JSON.parse(data.textContent), redraw));
    redraw();
    // Another tab changed progress, or the browser restored this page from its back/forward cache.
    window.addEventListener("storage", function (e) { if (e.key === KEY || e.key === null) redraw(); });
    window.addEventListener("pageshow", function (e) { if (e.persisted) redraw(); });
  });
})();
