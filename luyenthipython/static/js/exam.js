/* Phòng thi thử: tính giờ, bảng câu hỏi, nộp bài, xem lại có giải thích. */
(function () {
  "use strict";
  const { md, esc, hl, api, Sound, confetti, openTemplate, closeModal, fmtTime, iconSvg } = window.PQ;
  const CFG = window.CFG;
  const $ = (id) => document.getElementById(id);
  const LETTERS = "ABCDEF";

  const S = { runId: null, qs: [], idx: 0, answers: {}, flags: new Set(), deadline: 0, timer: null, submitted: false, leaving: false };

  const el = (tag, cls, html) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html !== undefined) n.innerHTML = html;
    return n;
  };

  async function start() {
    try {
      const d = await api("/api/runs", { mode: "exam", lesson_id: CFG.lessonId, unit_id: CFG.unitId });
      S.runId = d.run_id;
      S.qs = d.questions;
      S.deadline = Date.now() + (d.time_limit || S.qs.length * 120) * 1000;
      buildPalette();
      show(0);
      tick();
      S.timer = setInterval(tick, 1000);
      window.addEventListener("beforeunload", guardUnload);
    } catch (e) {
      $("exam-q").innerHTML = '<div class="card center"><p>Không tải được đề thi. Hãy thử lại sau.</p><a class="btn btn-blue" href="' + CFG.backUrl + '">Quay lại</a></div>';
    }
  }

  function guardUnload(e) {
    if (!S.submitted && !S.leaving) { e.preventDefault(); e.returnValue = ""; }
  }

  // ------------------------------------------------------------ đồng hồ
  function tick() {
    const left = Math.round((S.deadline - Date.now()) / 1000);
    const timer = $("timer");
    timer.querySelector("span").textContent = fmtTime(left);
    timer.classList.toggle("warn", left <= 300);
    if (left <= 0 && !S.submitted) doSubmit(true);
  }

  // ------------------------------------------------------------ bảng câu hỏi
  function buildPalette() {
    const pal = $("palette");
    pal.innerHTML = "";
    S.qs.forEach((q, i) => {
      const b = el("button", "pal", String(i + 1));
      b.type = "button";
      b.addEventListener("click", () => show(i));
      pal.appendChild(b);
    });
    refreshPalette();
  }

  function refreshPalette() {
    const pal = $("palette").children;
    S.qs.forEach((q, i) => {
      pal[i].className = "pal" + (S.answers[q.id] !== undefined ? " done" : "") +
        (S.flags.has(q.id) ? " flag" : "") + (i === S.idx ? " current" : "");
    });
    $("answered-count").textContent = Object.keys(S.answers).length + "/" + S.qs.length;
  }

  // ------------------------------------------------------------ hiển thị câu hỏi
  function show(i) {
    if (i < 0 || i >= S.qs.length) return;
    S.idx = i;
    const q = S.qs[i];
    const box = $("exam-q");
    box.innerHTML = "";
    const wrap = el("div", "q-wrap q-anim");
    wrap.appendChild(el("div", "q-number", "Câu " + (i + 1) + " / " + S.qs.length));
    wrap.appendChild(el("div", "exam-prompt md", md(q.prompt) + (q.code ? md("```python\n" + q.code + "\n```") : "")));
    const list = el("div", "options");
    q.options.forEach((opt, j) => {
      const b = el("button", "option" + (S.answers[q.id] === j ? " selected" : ""));
      b.type = "button";
      b.innerHTML = '<span class="key">' + LETTERS[j] + '</span><span class="opt-body md">' + md(opt) + "</span>";
      b.addEventListener("click", () => choose(j));
      list.appendChild(b);
    });
    wrap.appendChild(list);
    box.appendChild(wrap);
    hl(box);
    $("prev").disabled = i === 0;
    $("next").disabled = i === S.qs.length - 1;
    $("flag").classList.toggle("on", S.flags.has(q.id));
    refreshPalette();
    window.scrollTo({ top: 0 });
  }

  function choose(j) {
    const q = S.qs[S.idx];
    if (S.submitted || j >= q.options.length) return;
    S.answers[q.id] = j;
    [...document.querySelectorAll("#exam-q .option")].forEach((b, k) => b.classList.toggle("selected", k === j));
    Sound.play("tap");
    refreshPalette();
  }

  // ------------------------------------------------------------ nộp bài
  function askSubmit() {
    const missing = S.qs.length - Object.keys(S.answers).length;
    const body = openTemplate("tpl-submit");
    body.querySelector("[data-msg]").textContent = missing
      ? "Bạn còn " + missing + " câu chưa làm. Câu bỏ trống sẽ không được tính điểm."
      : "Bạn đã làm hết " + S.qs.length + " câu. Nộp bài ngay nhé?";
    body.querySelector("[data-confirm]").addEventListener("click", () => { closeModal(); doSubmit(false); });
  }

  async function doSubmit(auto) {
    if (S.submitted) return;
    S.submitted = true;
    clearInterval(S.timer);
    $("submit").disabled = true;
    try {
      const r = await api("/api/runs/" + S.runId + "/submit", { answers: S.answers });
      renderResult(r, auto);
    } catch (e) {
      S.submitted = false;
      $("submit").disabled = false;
      S.timer = setInterval(tick, 1000);
      alert("Không nộp được bài. Kiểm tra kết nối rồi thử lại!");
    }
  }

  // ------------------------------------------------------------ kết quả
  function renderResult(r, auto) {
    $("exam-layout").hidden = true;
    $("exam-foot").hidden = true;
    $("timer").hidden = true;
    const pct = Math.round((r.score / r.total) * 100);
    const res = $("result");
    res.hidden = false;
    res.innerHTML = "";

    const hero = el("div", "result-hero");
    hero.appendChild($(pct >= 50 ? "tpl-mascot-cheer" : "tpl-mascot-sad").content.cloneNode(true));
    const verdict = pct >= 85 ? "Xuất sắc!" : pct >= 65 ? "Làm tốt lắm!" : pct >= 50 ? "Đạt yêu cầu!" : "Cố gắng thêm nhé!";
    hero.insertAdjacentHTML("beforeend",
      (auto ? '<p class="muted">Hết giờ, bài đã được nộp tự động.</p>' : "") +
      "<h1>" + verdict + "</h1>" +
      '<div class="score-ring" style="--p:' + pct + ";--c:" + (pct >= 80 ? "var(--green)" : pct >= 50 ? "var(--orange)" : "var(--red)") + '">' +
      "<div><b>" + r.score + "/" + r.total + "</b><small>" + pct + "% đúng</small></div></div>" +
      '<div class="result-cards">' +
      '<div class="rc rc-xp"><div class="rc-head">XP nhận được</div><div class="rc-val">' + iconSvg("bolt") + "+" + r.xp + "</div></div>" +
      '<div class="rc rc-time"><div class="rc-head">Thời gian</div><div class="rc-val">' + iconSvg("timer") + fmtTime(r.duration) + "</div></div>" +
      "</div>" +
      (r.streak_extended ? '<div class="streak-banner">' + iconSvg("fire") + "<span>Chuỗi " + r.streak + " ngày!</span></div>" : ""));
    res.appendChild(hero);

    const actions = el("div", "result-actions");
    actions.innerHTML =
      '<a class="btn btn-ghost" href="' + CFG.backUrl + '">Về trang thi thử</a>' +
      (r.score < r.total ? '<a class="btn btn-red" href="/practice">Ôn câu sai</a>' : "") +
      '<a class="btn btn-blue" href="' + location.pathname + '">Làm lại</a>';
    res.appendChild(actions);

    // Thống kê theo chủ đề
    const topics = {};
    r.review.forEach((q) => {
      const t = q.topic || "Khác";
      topics[t] = topics[t] || { ok: 0, n: 0 };
      topics[t].n += 1;
      if (q.correct) topics[t].ok += 1;
    });
    const names = Object.keys(topics);
    // Chỉ hữu ích khi mỗi chủ đề gom được nhiều câu (đề DATA1002/INFO1110 mỗi câu một chủ đề riêng)
    if (names.length > 1 && names.length <= r.review.length / 2) {
      const card = el("div", "card");
      card.appendChild(el("h2", "", "Kết quả theo chủ đề"));
      const list = el("div", "topic-list");
      names.sort((a, b) => topics[a].ok / topics[a].n - topics[b].ok / topics[b].n).forEach((t) => {
        const v = topics[t], p = Math.round((v.ok / v.n) * 100);
        list.insertAdjacentHTML("beforeend",
          '<div class="topic-row' + (p < 50 ? " weak" : "") + '"><span>' + esc(t) + '</span>' +
          '<div class="bar"><span style="width:' + p + '%"></span></div><b>' + v.ok + "/" + v.n + "</b></div>");
      });
      card.appendChild(list);
      res.appendChild(card);
    }

    // Xem lại từng câu
    const head = el("div", "filter-tabs");
    head.innerHTML = '<h2>Xem lại bài làm</h2><div class="tabs"><button class="tab active" data-f="all">Tất cả</button>' +
      '<button class="tab" data-f="bad">Câu sai (' + (r.total - r.score) + ")</button></div>";
    res.appendChild(head);
    const review = el("div", "review");
    r.review.forEach((q, i) => review.appendChild(reviewItem(q, i)));
    res.appendChild(review);
    head.addEventListener("click", (e) => {
      const tab = e.target.closest("[data-f]");
      if (!tab) return;
      head.querySelectorAll(".tab").forEach((t) => t.classList.toggle("active", t === tab));
      review.querySelectorAll(".review-item").forEach((it) => (it.hidden = tab.dataset.f === "bad" && it.classList.contains("ok")));
    });

    hl(res);
    window.scrollTo({ top: 0 });
    Sound.play(pct >= 50 ? "finish" : "wrong");
    if (pct >= 80) confetti();
  }

  function plain(text) {
    return String(text || "").replace(/```[\s\S]*?```/g, " [code] ").replace(/[`*]/g, "").replace(/\s+/g, " ").trim();
  }

  function reviewItem(q, i) {
    const d = el("details", "review-item " + (q.correct ? "ok" : "bad"));
    const given = q.given === undefined || q.given === null ? null : q.given;
    d.innerHTML =
      '<summary><span class="rv-badge">' + iconSvg(q.correct ? "check" : "close") + "</span>" +
      '<span class="rv-sum">Câu ' + (i + 1) + ". " + esc(plain(q.prompt)) + "</span>" +
      (q.topic ? '<span class="q-topic">' + esc(q.topic) + "</span>" : "") + "</summary>";
    const body = el("div", "rv-body");
    body.innerHTML = '<div class="exam-prompt md">' + md(q.prompt) + "</div>";
    const opts = el("div", "options");
    q.options.forEach((opt, j) => {
      let cls = "option";
      if (j === q.answer) cls += " correct";
      else if (j === given) cls += " wrong";
      const b = el("div", cls);
      b.innerHTML = '<span class="key">' + LETTERS[j] + '</span><span class="opt-body md">' + md(opt) + "</span>";
      opts.appendChild(b);
    });
    body.appendChild(opts);
    body.insertAdjacentHTML("beforeend",
      '<div class="rv-explain">' + (given === null ? "<b>Bạn bỏ trống câu này.</b> " : "") +
      "<b>Đáp án đúng: " + LETTERS[q.answer] + ".</b> " + (q.explanation ? md(q.explanation).replace(/^<p>|<\/p>$/g, "") : "") + "</div>");
    d.appendChild(body);
    return d;
  }

  // ------------------------------------------------------------ sự kiện
  $("prev").addEventListener("click", () => show(S.idx - 1));
  $("next").addEventListener("click", () => show(S.idx + 1));
  $("flag").addEventListener("click", () => {
    const q = S.qs[S.idx];
    if (!q) return;
    if (S.flags.has(q.id)) S.flags.delete(q.id); else S.flags.add(q.id);
    $("flag").classList.toggle("on", S.flags.has(q.id));
    refreshPalette();
  });
  $("submit").addEventListener("click", () => S.runId && !S.submitted && askSubmit());
  $("quit").addEventListener("click", () => {
    if (!S.runId || S.submitted) { location.href = CFG.backUrl; return; }
    const body = openTemplate("tpl-quit");
    body.querySelector("a").addEventListener("click", () => (S.leaving = true));
  });

  document.addEventListener("keydown", (e) => {
    if (!$("modal").hidden || S.submitted || !S.qs.length) return;
    const k = e.key.toUpperCase();
    if (k === "ARROWRIGHT") show(S.idx + 1);
    else if (k === "ARROWLEFT") show(S.idx - 1);
    else if (/^[1-6]$/.test(k)) choose(Number(k) - 1);
    else if (LETTERS.includes(k) && k.length === 1) choose(LETTERS.indexOf(k));
  });

  start();
})();
