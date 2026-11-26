/* TechPanta-style HUD augmentation for the portfolio shell. */
(function () {
  "use strict";

  var progress = document.querySelector(".hud-progress span");
  function update() {
    if (!progress) return;
    var max = document.documentElement.scrollHeight - window.innerHeight;
    var ratio = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
    document.documentElement.style.setProperty("--scroll", ratio.toFixed(3));
  }
  window.addEventListener("scroll", update, { passive: true });
  window.addEventListener("resize", update);
  update();

  /* P6 — filter changes are state transitions, not just instant swaps. */
  document.querySelectorAll(".filter-button").forEach(function (button) {
    button.addEventListener("click", function () {
      document.querySelectorAll(".project-card").forEach(function (card) {
        if (!card.hidden && card.animate) {
          card.animate(
            [{ opacity: 0.4, transform: "scale(.985)" }, { opacity: 1, transform: "none" }],
            { duration: 180, easing: "cubic-bezier(.2,.7,.2,1)" }
          );
        }
      });
    });
  });
})();
