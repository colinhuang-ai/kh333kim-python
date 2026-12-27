/* Tiện ích dùng chung: markdown, highlight, API, âm thanh, pháo giấy, modal. */
(function () {
  "use strict";

  // ------------------------------------------------------------ storage an toàn
  const store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : v; } catch (e) { return d; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* bỏ qua */ } },
  };

  // ------------------------------------------------------------ markdown thu gọn
  const ESC = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ESC[c]);

  function inline(s) {
    return s.split(/(`[^`]+`)/g).map((p) => {
      if (/^`[^`]+`$/.test(p)) return "<code>" + esc(p.slice(1, -1)) + "</code>";
      return esc(p)
        .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
        .replace(/(^|[^*\w])\*([^*\s][^*]*?)\*(?![*\w])/g, "$1<em>$2</em>");
    }).join("");
  }

  function md(text) {
    if (!text) return "";
    const lines = String(text).replace(/\r/g, "").split("\n");
    let html = "", para = [], list = [];
    const flushPara = () => {
      if (para.length) { html += "<p>" + para.map(inline).join("<br>") + "</p>"; para = []; }
    };
    const flushList = () => {
      if (list.length) { html += "<ul>" + list.map((li) => "<li>" + inline(li) + "</li>").join("") + "</ul>"; list = []; }
    };
    const flush = () => { flushPara(); flushList(); };
    for (let i = 0; i < lines.length; i++) {
      const line = lines[i];
      const fence = line.match(/^\s*```\s*(\w*)/);
      if (fence) {
        flush();
        const code = [];
        i++;
        while (i < lines.length && !/^\s*```/.test(lines[i])) code.push(lines[i++]);
        let lang = fence[1] || "python";
        if (lang === "text" || lang === "txt") lang = "plaintext";
        html += '<pre><code class="language-' + lang + '">' + esc(code.join("\n")) + "</code></pre>";
      } else if (/^\s*[-*]\s+/.test(line)) {
        flushPara();
        list.push(line.replace(/^\s*[-*]\s+/, ""));
      } else if (!line.trim()) {
        flush();
      } else {
        flushList();
        para.push(line);
      }
    }
    flush();
    return html;
  }

  function hl(root) {
    if (!window.hljs) {
      window.addEventListener("load", () => window.hljs && hl(root), { once: true });
      return;
    }
    hljs.configure({ ignoreUnescapedHTML: true });
    root.querySelectorAll("pre code:not([data-hl])").forEach((el) => {
      el.dataset.hl = "1";
      try { hljs.highlightElement(el); } catch (e) { /* bỏ qua */ }
    });
  }

  function hlText(code) {
    if (window.hljs) {
      try { return hljs.highlight(code, { language: "python", ignoreIllegals: true }).value; } catch (e) { /* bỏ qua */ }
    }
    return esc(code);
  }

  // ------------------------------------------------------------ API
  async function api(url, data) {
    const res = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data || {}),
    });
    let body = {};
    try { body = await res.json(); } catch (e) { /* bỏ qua */ }
    if (!res.ok) {
      const err = new Error(body.error || "HTTP " + res.status);
      err.status = res.status;
      err.body = body;
      throw err;
    }
    return body;
  }

  // ------------------------------------------------------------ âm thanh (WebAudio)
  let ctx = null;
  const Sound = {
    get on() { return store.get("pyq-sound", "on") !== "off"; },
    toggle() { store.set("pyq-sound", this.on ? "off" : "on"); return this.on; },
    play(kind) {
      if (!this.on) return;
      try {
        ctx = ctx || new (window.AudioContext || window.webkitAudioContext)();
        const seqs = {
          correct: [[880, 0, 0.09, "sine"], [1318, 0.09, 0.16, "sine"]],
          wrong: [[196, 0, 0.16, "square"], [147, 0.12, 0.22, "square"]],
          tap: [[660, 0, 0.04, "triangle"]],
          finish: [[523, 0, 0.12, "triangle"], [659, 0.12, 0.12, "triangle"], [784, 0.24, 0.12, "triangle"], [1047, 0.36, 0.3, "triangle"]],
        };
        const t0 = ctx.currentTime;
        (seqs[kind] || []).forEach(([f, start, dur, type]) => {
          const o = ctx.createOscillator(), g = ctx.createGain();
          o.type = type; o.frequency.value = f;
          const vol = type === "square" ? 0.05 : 0.14;
          g.gain.setValueAtTime(0.0001, t0 + start);
          g.gain.exponentialRampToValueAtTime(vol, t0 + start + 0.01);
          g.gain.exponentialRampToValueAtTime(0.0001, t0 + start + dur);
          o.connect(g).connect(ctx.destination);
          o.start(t0 + start); o.stop(t0 + start + dur + 0.02);
        });
      } catch (e) { /* trình duyệt không hỗ trợ */ }
    },
  };

  // ------------------------------------------------------------ pháo giấy
  function confetti(duration = 2600) {
    if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const c = document.createElement("canvas");
    c.id = "confetti";
    document.body.appendChild(c);
    const g = c.getContext("2d");
    const resize = () => { c.width = innerWidth * devicePixelRatio; c.height = innerHeight * devicePixelRatio; };
    resize();
    const colors = ["#58cc02", "#1cb0f6", "#ff9600", "#ffc800", "#ce82ff", "#ff4b4b", "#ff86d0"];
    const parts = Array.from({ length: 160 }, () => ({
      x: c.width / 2 + (Math.random() - 0.5) * c.width * 0.3,
      y: c.height * 0.45,
      vx: (Math.random() - 0.5) * 22 * devicePixelRatio,
      vy: (-Math.random() * 22 - 8) * devicePixelRatio,
      s: (6 + Math.random() * 8) * devicePixelRatio,
      r: Math.random() * Math.PI, vr: (Math.random() - 0.5) * 0.3,
      color: colors[(Math.random() * colors.length) | 0],
    }));
    const start = performance.now();
    (function frame(now) {
      const t = now - start;
      g.clearRect(0, 0, c.width, c.height);
      parts.forEach((p) => {
        p.vy += 0.55 * devicePixelRatio; p.vx *= 0.99;
        p.x += p.vx; p.y += p.vy; p.r += p.vr;
        g.save(); g.translate(p.x, p.y); g.rotate(p.r);
        g.globalAlpha = Math.max(0, 1 - t / duration);
        g.fillStyle = p.color; g.fillRect(-p.s / 2, -p.s / 4, p.s, p.s / 2);
        g.restore();
      });
      if (t < duration) requestAnimationFrame(frame); else c.remove();
    })(start);
  }

  // ------------------------------------------------------------ modal
  const backdrop = document.getElementById("modal");
  const modalBody = document.getElementById("modal-body");
  let onClose = null;

  function openModal(content, opts = {}) {
    modalBody.innerHTML = "";
    if (typeof content === "string") modalBody.innerHTML = content;
    else modalBody.appendChild(content);
    backdrop.querySelector(".modal-close").hidden = opts.closable === false;
    backdrop.dataset.locked = opts.closable === false ? "1" : "";
    onClose = opts.onClose || null;
    backdrop.hidden = false;
    hl(modalBody);
    const focusable = modalBody.querySelector("button, a");
    if (focusable) focusable.focus();
    return modalBody;
  }
  function closeModal() {
    if (backdrop.hidden) return;
    backdrop.hidden = true;
    if (onClose) { const f = onClose; onClose = null; f(); }
  }
  function openTemplate(id, opts) {
    const tpl = document.getElementById(id);
    return openModal(tpl.content.cloneNode(true), opts);
  }
  backdrop.addEventListener("click", (e) => {
    if (e.target.closest("[data-close]") || (e.target === backdrop && !backdrop.dataset.locked)) closeModal();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !backdrop.hidden && !backdrop.dataset.locked) { e.stopPropagation(); closeModal(); }
  }, true);

  const fmtTime = (sec) => {
    sec = Math.max(0, Math.round(sec));
    const h = Math.floor(sec / 3600), m = Math.floor((sec % 3600) / 60), s = sec % 60;
    const mm = h ? String(m).padStart(2, "0") : m;
    return (h ? h + ":" : "") + mm + ":" + String(s).padStart(2, "0");
  };

  const iconSvg = (name) =>
    '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="' + ((window.ICONS || {})[name] || "") + '"/></svg>';

  window.PQ = { md, esc, hl, hlText, api, Sound, confetti, openModal, openTemplate, closeModal, fmtTime, iconSvg, store };

  // ------------------------------------------------------------ trang lộ trình
  document.addEventListener("click", (e) => {
    const nodeBtn = e.target.closest("[data-pop]");
    const openPops = document.querySelectorAll(".node-pop:not([hidden])");
    if (nodeBtn) {
      const pop = nodeBtn.parentElement.querySelector(".node-pop");
      const wasHidden = pop.hidden;
      openPops.forEach((p) => { p.hidden = true; p.parentElement.classList.remove("pop-open"); });
      pop.hidden = !wasHidden;
      nodeBtn.parentElement.classList.toggle("pop-open", wasHidden);
      if (wasHidden) Sound.play("tap");
      return;
    }
    if (!e.target.closest(".node-pop")) openPops.forEach((p) => { p.hidden = true; p.parentElement.classList.remove("pop-open"); });

    const guideBtn = e.target.closest("[data-guide]");
    if (guideBtn) {
      const ids = JSON.parse(document.getElementById("guide-ids").textContent);
      const idx = ids.indexOf(Number(guideBtn.dataset.guide));
      const guides = JSON.parse(document.getElementById("guides").textContent);
      const titles = JSON.parse(document.getElementById("guide-titles").textContent);
      openModal('<div class="guide"><h2>' + esc(titles[idx]) + '</h2><div class="md">' + md(guides[idx]) + "</div></div>");
    }
  });

  // Cuộn tới bài đang học
  const current = document.querySelector(".node-current");
  if (current) current.scrollIntoView({ block: "center" });
})();
