/* Shared animation engine for the fresh portfolio and its five sites. */
(function () {
  "use strict";

  var root = document.documentElement;
  var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var lite = root.dataset.fxq === "lite" || root.classList.contains("lowgpu");

  /* HUD rail */
  var bar = document.querySelector(".hud-progress span");
  function progress() {
    if (!bar) return;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var ratio = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    root.style.setProperty("--scroll", ratio.toFixed(3));
  }
  window.addEventListener("scroll", progress, { passive: true });
  window.addEventListener("resize", progress);
  progress();

  /* Staggered state reveals */
  var reveals = Array.prototype.slice.call(document.querySelectorAll(".reveal"));
  reveals.forEach(function (el, i) {
    if (!el.style.getPropertyValue("--delay")) {
      el.style.setProperty("--delay", Math.min(i, 9) * 65 + "ms");
    }
  });
  if ("IntersectionObserver" in window && !reduced) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -8% 0px" });
    reveals.forEach(function (el) { observer.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }

  /* Count-up data */
  if (!reduced) {
    document.querySelectorAll("[data-count]").forEach(function (el) {
      var target = parseFloat(el.getAttribute("data-count"));
      var suffix = el.getAttribute("data-suffix") || "";
      if (!isFinite(target)) return;
      var start = performance.now();
      var duration = 1100;
      function frame(now) {
        var p = Math.min(1, (now - start) / duration);
        var eased = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(target * eased) + suffix;
        if (p < 1) requestAnimationFrame(frame);
      }
      requestAnimationFrame(frame);
    });
  }

  /* Text scramble on hero words */
  if (!reduced) {
    document.querySelectorAll("[data-scramble]").forEach(function (el) {
      var original = el.textContent;
      var glyphs = "01<>/\\[]{}#_SYS";
      var start = performance.now();
      var duration = 850;
      function frame(now) {
        var p = Math.min(1, (now - start) / duration);
        var settled = Math.floor(p * original.length);
        var out = "";
        for (var i = 0; i < original.length; i += 1) {
          if (original[i] === " ") { out += " "; continue; }
          out += i < settled ? original[i] : glyphs[Math.floor(Math.random() * glyphs.length)];
        }
        el.textContent = out;
        if (p < 1) requestAnimationFrame(frame); else el.textContent = original;
      }
      requestAnimationFrame(frame);
    });
  }

  /* 3D card tilt */
  if (!reduced && !lite) {
    document.querySelectorAll("[data-tilt]").forEach(function (card) {
      card.addEventListener("pointermove", function (e) {
        var r = card.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - 0.5;
        var y = (e.clientY - r.top) / r.height - 0.5;
        card.style.setProperty("--ry", (x * 9).toFixed(2) + "deg");
        card.style.setProperty("--rx", (-y * 9).toFixed(2) + "deg");
      });
      card.addEventListener("pointerleave", function () {
        card.style.setProperty("--ry", "0deg");
        card.style.setProperty("--rx", "0deg");
      });
    });

    /* Magnetic buttons */
    document.querySelectorAll(".btn").forEach(function (btn) {
      btn.addEventListener("pointermove", function (e) {
        var r = btn.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - 0.5;
        var y = (e.clientY - r.top) / r.height - 0.5;
        btn.style.transform = "translate(" + (x * 8).toFixed(1) + "px," + (y * 6).toFixed(1) + "px)";
      });
      btn.addEventListener("pointerleave", function () { btn.style.transform = ""; });
    });

    /* Cursor spotlight */
    var spot = document.querySelector(".spotlight");
    if (spot) {
      window.addEventListener("pointermove", function (e) {
        spot.style.setProperty("--mx", e.clientX + "px");
        spot.style.setProperty("--my", e.clientY + "px");
      }, { passive: true });
    }

    /* Particle network */
    var canvas = document.querySelector(".particles");
    if (canvas && canvas.getContext) {
      var ctx = canvas.getContext("2d");
      if (ctx) {
        var w = 0, h = 0, dpr = 1, points = [];
        var mouse = { x: -9999, y: -9999 };
        function resize() {
          w = window.innerWidth;
          h = window.innerHeight;
          dpr = Math.min(window.devicePixelRatio || 1, 2);
          canvas.width = Math.floor(w * dpr);
          canvas.height = Math.floor(h * dpr);
          ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
          var count = Math.min(76, Math.max(26, Math.floor((w * h) / 22000)));
          points = [];
          for (var i = 0; i < count; i += 1) {
            points.push({
              x: Math.random() * w,
              y: Math.random() * h,
              vx: (Math.random() - 0.5) * 0.26,
              vy: (Math.random() - 0.5) * 0.26,
              r: Math.random() * 1.3 + 0.6
            });
          }
        }
        window.addEventListener("pointermove", function (e) { mouse.x = e.clientX; mouse.y = e.clientY; }, { passive: true });
        window.addEventListener("resize", resize);
        resize();
        function tick() {
          ctx.clearRect(0, 0, w, h);
          for (var i = 0; i < points.length; i += 1) {
            var p = points[i];
            p.x += p.vx;
            p.y += p.vy;
            if (p.x < 0 || p.x > w) p.vx *= -1;
            if (p.y < 0 || p.y > h) p.vy *= -1;
            var dx = p.x - mouse.x;
            var dy = p.y - mouse.y;
            var md = Math.sqrt(dx * dx + dy * dy);
            if (md < 110 && md > 0) {
              p.x += (dx / md) * 0.7;
              p.y += (dy / md) * 0.7;
            }
            ctx.beginPath();
            ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
            ctx.fillStyle = "rgba(56,225,255,.55)";
            ctx.fill();
            for (var j = i + 1; j < points.length; j += 1) {
              var q = points[j];
              var lx = p.x - q.x;
              var ly = p.y - q.y;
              var dist = Math.sqrt(lx * lx + ly * ly);
              if (dist < 125) {
                ctx.beginPath();
                ctx.moveTo(p.x, p.y);
                ctx.lineTo(q.x, q.y);
                ctx.strokeStyle = "rgba(56,225,255," + (0.16 * (1 - dist / 125)).toFixed(3) + ")";
                ctx.lineWidth = 0.7;
                ctx.stroke();
              }
            }
          }
          requestAnimationFrame(tick);
        }
        requestAnimationFrame(tick);
      }
    }
  }

  /* Active nav state + footer year */
  var current = location.pathname.split("/").pop() || "index.html";
  document.querySelectorAll(".nav a").forEach(function (a) {
    var href = a.getAttribute("href");
    if (href === current) a.classList.add("active");
  });
  var year = document.querySelector("[data-year]");
  if (year) year.textContent = String(new Date().getFullYear());
})();
