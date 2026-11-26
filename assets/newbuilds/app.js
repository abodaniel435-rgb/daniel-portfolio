/* GitHub-safe client backend: auth, persistence, dashboards and progressive motion. */
(function () {
  "use strict";

  var site = document.body.dataset.site || "site";
  var KEY = "newbuilds_" + site + "_";

  function read(name, fallback) {
    try {
      var raw = localStorage.getItem(KEY + name);
      return raw ? JSON.parse(raw) : fallback;
    } catch (e) { return fallback; }
  }
  function write(name, value) {
    localStorage.setItem(KEY + name, JSON.stringify(value));
  }
  function users() { return read("users", []); }
  function records() { return read("records", []); }
  function session() { return read("session", null); }

  function hash(value) {
    var h = 0;
    for (var i = 0; i < value.length; i += 1) {
      h = ((h << 5) - h + value.charCodeAt(i)) | 0;
    }
    return "h_" + Math.abs(h).toString(36);
  }

  function register(name, email, password) {
    var list = users();
    email = String(email || "").trim().toLowerCase();
    if (!name || !email || !password) return { ok: false, msg: "All fields are required." };
    if (list.some(function (u) { return u.email === email; })) {
      return { ok: false, msg: "That email is already registered." };
    }
    var user = { id: "U" + Date.now().toString(36).toUpperCase(), name: name, email: email, pass: hash(password) };
    list.push(user);
    write("users", list);
    write("session", { id: user.id, name: user.name, email: user.email });
    return { ok: true, msg: "Account created. Redirecting..." };
  }

  function login(email, password) {
    email = String(email || "").trim().toLowerCase();
    var user = users().find(function (u) { return u.email === email && u.pass === hash(password); });
    if (!user) return { ok: false, msg: "Incorrect email or password." };
    write("session", { id: user.id, name: user.name, email: user.email });
    return { ok: true, msg: "Signed in. Redirecting..." };
  }

  function logout() {
    localStorage.removeItem(KEY + "session");
    location.reload();
  }

  function addRecord(type, data) {
    var list = records();
    var user = session();
    var rec = {
      id: "NB-" + Date.now().toString(36).toUpperCase(),
      type: type,
      data: data,
      user: user ? user.email : "guest",
      createdAt: new Date().toISOString()
    };
    list.unshift(rec);
    write("records", list);
    return rec;
  }

  function setStatus(form, msg, ok) {
    var el = form.querySelector("[data-form-status]");
    if (!el) return;
    el.textContent = msg;
    el.style.color = ok ? "var(--brand)" : "#ff8b7a";
  }

  document.querySelectorAll("[data-auth]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var fd = new FormData(form);
      var mode = form.dataset.auth;
      var result = mode === "register"
        ? register(fd.get("name"), fd.get("email"), fd.get("password"))
        : login(fd.get("email"), fd.get("password"));
      setStatus(form, result.msg, result.ok);
      if (result.ok) setTimeout(function () { location.href = "dashboard.html"; }, 650);
    });
  });

  document.querySelectorAll("[data-record]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var fd = new FormData(form);
      var data = {};
      fd.forEach(function (value, key) { data[key] = String(value).trim(); });
      var rec = addRecord(form.dataset.record, data);
      setStatus(form, "Saved " + rec.id + ". It now appears on your dashboard.", true);
      form.reset();
    });
  });

  document.querySelectorAll("[data-logout]").forEach(function (el) {
    el.addEventListener("click", function (e) { e.preventDefault(); logout(); });
  });

  function updateAuthUI() {
    var user = session();
    document.querySelectorAll("[data-auth-only]").forEach(function (el) {
      var want = el.dataset.authOnly;
      var show = want === "user" ? !!user : !user;
      el.style.display = show ? "" : "none";
    });
    document.querySelectorAll("[data-user-name]").forEach(function (el) {
      el.textContent = user ? user.name : "";
    });
  }

  function renderDashboard() {
    var host = document.querySelector("[data-records]");
    if (!host) return;
    var required = document.querySelector("[data-auth-required]");
    var content = document.querySelector("[data-dashboard-content]");
    var user = session();
    if (required) required.style.display = user ? "none" : "block";
    if (content) content.style.display = user ? "grid" : "none";
    if (!user) return;

    var all = records().filter(function (r) { return r.user === user.email; });
    var count = document.querySelector("[data-record-count]");
    if (count) count.textContent = String(all.length);
    var typeCount = document.querySelector("[data-type-count]");
    if (typeCount) {
      var types = {};
      all.forEach(function (r) { types[r.type] = (types[r.type] || 0) + 1; });
      typeCount.textContent = String(Object.keys(types).length);
    }
    host.textContent = "";
    if (!all.length) {
      var empty = document.createElement("p");
      empty.className = "form-note";
      empty.textContent = "No saved requests yet. Use any Enquiry, Booking or Order form and it will appear here.";
      host.appendChild(empty);
      return;
    }
    var table = document.createElement("table");
    var thead = document.createElement("thead");
    var headRow = document.createElement("tr");
    ["Reference", "Type", "Details", "Date"].forEach(function (label) {
      var th = document.createElement("th");
      th.textContent = label;
      headRow.appendChild(th);
    });
    thead.appendChild(headRow);
    table.appendChild(thead);
    var tbody = document.createElement("tbody");
    all.slice(0, 12).forEach(function (r) {
      var tr = document.createElement("tr");
      var id = document.createElement("td");
      var badge = document.createElement("span");
      badge.className = "badge";
      badge.textContent = r.id;
      id.appendChild(badge);
      var type = document.createElement("td");
      type.textContent = r.type;
      var details = document.createElement("td");
      details.textContent = Object.keys(r.data).slice(0, 3).map(function (k) { return k + ": " + r.data[k]; }).join(" · ");
      var date = document.createElement("td");
      date.textContent = new Date(r.createdAt).toLocaleDateString();
      tr.appendChild(id); tr.appendChild(type); tr.appendChild(details); tr.appendChild(date);
      tbody.appendChild(tr);
    });
    table.appendChild(tbody);
    host.appendChild(table);
  }

  /* Motion */
  document.documentElement.classList.add("js");
  var bar = document.querySelector(".progress span");
  function progress() {
    if (!bar) return;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var ratio = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    document.documentElement.style.setProperty("--scroll", ratio.toFixed(3));
  }
  window.addEventListener("scroll", progress, { passive: true });
  window.addEventListener("resize", progress);
  progress();

  var reveals = Array.prototype.slice.call(document.querySelectorAll(".reveal"));
  reveals.forEach(function (el, i) {
    if (!el.style.getPropertyValue("--delay")) el.style.setProperty("--delay", Math.min(i, 8) * 55 + "ms");
  });
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add("in"); io.unobserve(entry.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }

  document.querySelectorAll("[data-count]").forEach(function (el) {
    var target = Number(el.dataset.count);
    if (!isFinite(target)) return;
    var start = performance.now();
    function step(now) {
      var p = Math.min(1, (now - start) / 1000);
      el.textContent = String(Math.round(target * (1 - Math.pow(1 - p, 3)))) + (el.dataset.suffix || "");
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  });

  var current = location.pathname.split("/").pop() || "index.html";
  document.querySelectorAll(".nav a").forEach(function (a) {
    if (a.getAttribute("href") === current) a.classList.add("active");
  });

  updateAuthUI();
  renderDashboard();
})();
