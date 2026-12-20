// Middle-click autoscroll (vertical), like the Windows browser feature.
//
// Click the wheel, then move the mouse above or below the marker: the pane
// under the cursor scrolls, faster the farther you move. Click any button,
// press Esc, or turn the wheel to stop. Holding the wheel down while moving
// also works; releasing it then stops.
//
// macOS browsers have no built-in autoscroll; on Windows this replaces the
// browser's own so both behave the same. Middle-click on a link still opens
// it in a new tab.
(function () {
  "use strict";

  const DEAD_ZONE = 12;   // px around the marker where nothing scrolls
  const LINEAR = 0.08;    // speed grows gently near the marker...
  const CURVE = 0.0006;   // ...and faster farther away
  const MAX_STEP = 60;    // px per frame cap
  const HOLD_MS = 250;    // held longer than this and moved: release stops

  let active = null;      // { target, startY, mouseY, carry, marker, raf, downAt, moved }

  function isScrollable(el) {
    if (el === document.scrollingElement) {
      return el.scrollHeight > window.innerHeight;
    }
    const oy = getComputedStyle(el).overflowY;
    return (oy === "auto" || oy === "scroll") && el.scrollHeight > el.clientHeight + 1;
  }

  function findScrollTarget(el) {
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
      if (isScrollable(n)) return n;
    }
    const root = document.scrollingElement || document.documentElement;
    return isScrollable(root) ? root : null;
  }

  function makeMarker(x, y) {
    const m = document.createElement("div");
    m.setAttribute("aria-hidden", "true");
    m.textContent = "↕";
    Object.assign(m.style, {
      position: "fixed",
      left: x - 14 + "px",
      top: y - 14 + "px",
      width: "28px",
      height: "28px",
      lineHeight: "26px",
      textAlign: "center",
      fontSize: "18px",
      color: "#333",
      background: "rgba(255,255,255,0.9)",
      border: "1px solid #888",
      borderRadius: "50%",
      boxShadow: "0 1px 4px rgba(0,0,0,0.25)",
      zIndex: "2147483647",
      pointerEvents: "none",
      userSelect: "none",
    });
    document.body.appendChild(m);
    return m;
  }

  function tick() {
    if (!active) return;
    const d = active.mouseY - active.startY;
    const beyond = Math.abs(d) - DEAD_ZONE;
    if (beyond > 0) {
      const step = Math.min(MAX_STEP, beyond * LINEAR + beyond * beyond * CURVE);
      active.carry += Math.sign(d) * step;
      const whole = Math.trunc(active.carry);
      if (whole !== 0) {
        active.target.scrollTop += whole;
        active.carry -= whole;
      }
    }
    active.raf = requestAnimationFrame(tick);
  }

  function stop() {
    if (!active) return;
    cancelAnimationFrame(active.raf);
    active.marker.remove();
    document.documentElement.style.cursor = active.prevCursor;
    active = null;
  }

  function start(e, target) {
    active = {
      target,
      startY: e.clientY,
      mouseY: e.clientY,
      carry: 0,
      marker: makeMarker(e.clientX, e.clientY),
      downAt: performance.now(),
      moved: false,
      prevCursor: document.documentElement.style.cursor,
      raf: 0,
    };
    document.documentElement.style.cursor = "ns-resize";
    active.raf = requestAnimationFrame(tick);
  }

  document.addEventListener("mousedown", (e) => {
    if (active) {
      // Any click while scrolling stops it, and is not passed on.
      e.preventDefault();
      e.stopPropagation();
      stop();
      return;
    }
    if (e.button !== 1) return;
    if (e.target.closest && e.target.closest("a[href]")) return;
    const target = findScrollTarget(e.target);
    if (!target) return;
    e.preventDefault();
    start(e, target);
  }, true);

  document.addEventListener("mousemove", (e) => {
    if (!active) return;
    active.mouseY = e.clientY;
    if (Math.abs(e.clientY - active.startY) > DEAD_ZONE) active.moved = true;
  }, true);

  document.addEventListener("mouseup", (e) => {
    if (!active || e.button !== 1) return;
    if (active.moved && performance.now() - active.downAt > HOLD_MS) stop();
  }, true);

  // Keep the middle click from triggering anything else while scrolling.
  document.addEventListener("auxclick", (e) => {
    if (e.button === 1 && active) e.preventDefault();
  }, true);

  document.addEventListener("keydown", (e) => {
    if (active && e.key === "Escape") { e.preventDefault(); stop(); }
  }, true);

  document.addEventListener("wheel", stop, { capture: true, passive: true });
  window.addEventListener("blur", stop);
  document.addEventListener("visibilitychange", () => { if (document.hidden) stop(); });
})();
