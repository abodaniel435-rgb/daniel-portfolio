/* Shared progressive-enhancement layer for every rebuilt site.
   No inline handlers, no framework, no blocking work before first paint. */
(function () {
  "use strict";

  document.documentElement.classList.add("js");

  /* P6 — HUD progress fallback when CSS scroll timelines are unsupported. */
  var progress = document.querySelector(".hud-progress span");
  function updateProgress() {
    if (!progress) return;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var ratio = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    document.documentElement.style.setProperty("--scroll", ratio.toFixed(3));
  }
  window.addEventListener("scroll", updateProgress, { passive: true });
  window.addEventListener("resize", updateProgress);
  updateProgress();

  var live = document.querySelector("[data-live]");
  function announce(message) {
    if (!live) return;
    live.textContent = message;
    live.classList.remove("saved");
    if (message.indexOf("Saved") === 0) {
      void live.offsetWidth;
      live.classList.add("saved");
    }
  }

  /* P6 — reveal encodes "entered viewport", never an endless loop. */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    reveals.forEach(function (el) { observer.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }

  var tbody = document.querySelector("[data-records]");
  var form = document.querySelector("[data-form]");
  var count = document.querySelector("[data-count]");
  var api = "api"; // relative: works at / and when mounted under /<slug>/

  function escapeHtml(value) {
    return String(value == null ? "" : value).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  function render(records) {
    if (!tbody) return;
    if (!records.length) {
      tbody.innerHTML = '<tr><td class="empty" colspan="5">No records yet. Add the first one above.</td></tr>';
    } else {
      tbody.innerHTML = records.map(function (r) {
        return "<tr>" +
          '<td class="mono">' + escapeHtml(String(r.id).padStart(3, "0")) + "</td>" +
          "<td>" + escapeHtml(r.title) + "</td>" +
          "<td>" + escapeHtml(r.detail || "—") + "</td>" +
          '<td class="mono">₦' + Number(r.amount || 0).toLocaleString("en-NG") + "</td>" +
          '<td class="mono">' + escapeHtml(r.created_at ? new Date(r.created_at * 1000).toISOString().slice(0, 10) : "—") +
          ' <button class="btn btn-ghost" style="min-height:28px;padding:0 .5rem" data-delete="' + escapeHtml(r.id) + '" aria-label="Delete record ' + escapeHtml(r.id) + '">Delete</button></td>' +
          "</tr>";
      }).join("");
    }
    if (count) count.textContent = records.length + (records.length === 1 ? " record" : " records") + " · stored locally";
    tbody.querySelectorAll("[data-delete]").forEach(function (button) {
      button.addEventListener("click", function () {
        var id = button.getAttribute("data-delete");
        fetch(api + "/records/" + encodeURIComponent(id), { method: "DELETE" })
          .then(function (res) { if (!res.ok) throw new Error("delete failed"); return load(); })
          .then(function () { announce("Record " + id + " deleted."); })
          .catch(function () { announce("Could not delete that record."); });
      });
    });
  }

  function load() {
    return fetch(api + "/records")
      .then(function (res) { if (!res.ok) throw new Error("load failed"); return res.json(); })
      .then(function (records) { render(records); return records; })
      .catch(function () { announce("The local API is unavailable. Start the server to use the live desk."); return []; });
  }

  if (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var data = new FormData(form);
      var payload = {
        title: String(data.get("title") || "").trim(),
        detail: String(data.get("detail") || "").trim(),
        amount: Number(data.get("amount") || 0)
      };
      if (!payload.title) { announce("Give the record a title first."); return; }
      var submit = form.querySelector('button[type="submit"]');
      if (submit) submit.disabled = true;
      fetch(api + "/records", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      })
        .then(function (res) { if (!res.ok) throw new Error("save failed"); return res.json(); })
        .then(function (record) {
          form.reset();
          announce("Saved record " + record.id + " — reversible with Delete.");
          return load();
        })
        .catch(function () { announce("Could not save. Check that the server is running."); })
        .finally(function () { if (submit) submit.disabled = false; });
    });
  }

  load();
})();
