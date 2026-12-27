/* Màn hình làm bài (lesson / practice) kiểu Duolingo. */
(function () {
  "use strict";
  const { md, esc, hl, hlText, api, Sound, confetti, openTemplate, fmtTime, iconSvg } = window.PQ;
  const CFG = window.CFG;
  const $ = (id) => document.getElementById(id);

  const stage = $("stage"), foot = $("foot"), checkBtn = $("check"), skipBtn = $("skip");
  const fb = $("feedback"), fill = $("progress-fill"), heartsEl = $("hearts"), comboEl = $("combo");

  const S = {
    runId: null, qs: {}, queue: [], total: 0, solved: new Set(), seen: new Set(),
    current: null, answer: null, phase: "answer", hearts: 0, combo: 0, busy: false,
    outOfHearts: false, finished: false, view: null,
  };

  const PRAISE = ["Tuyệt vời!", "Chính xác!", "Xuất sắc!", "Làm tốt lắm!", "Quá đỉnh!", "Chuẩn luôn!"];
  const KICKER = { mcq: "Chọn đáp án đúng", fill: "Điền vào chỗ trống", arrange: "Sắp xếp code" };

  const el = (tag, cls, html) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html !== undefined) n.innerHTML = html;
    return n;
  };

  // ------------------------------------------------------------ âm thanh
  const soundBtn = $("sound");
  const drawSound = () => { soundBtn.innerHTML = iconSvg(Sound.on ? "volume" : "mute"); };
  soundBtn.addEventListener("click", () => { Sound.toggle(); drawSound(); });
  drawSound();

  // ------------------------------------------------------------ khởi động
  async function start() {
    try {
      const d = await api("/api/runs", { mode: CFG.mode, lesson_id: CFG.lessonId });
      S.runId = d.run_id;
      d.questions.forEach((q) => (S.qs[q.id] = q));
      S.queue = d.questions.map((q) => q.id);
      S.total = S.queue.length;
      setHearts(d.hearts, false);
      next();
    } catch (e) {
      if (e.body && e.body.error === "no_hearts") openTemplate("tpl-hearts", { closable: false });
      else if (e.body && e.body.error === "empty") showError("Chưa có câu hỏi nào để luyện tập.");
      else showError("Không tải được bài học. Hãy thử lại nhé!");
    }
  }

  function showError(msg) {
    const body = openTemplate("tpl-error", { closable: false });
    body.querySelector("[data-msg]").textContent = msg;
  }

  function setHearts(n, hit) {
    S.hearts = n;
    heartsEl.querySelector("b").textContent = n;
    if (hit) {
      heartsEl.classList.remove("hit");
      void heartsEl.offsetWidth;
      heartsEl.classList.add("hit");
    }
  }

  function updateProgress() {
    fill.style.width = (S.total ? (S.solved.size / S.total) * 100 : 0) + "%";
  }

  // ------------------------------------------------------------ hiển thị câu hỏi
  function next() {
    if (!S.queue.length) return finish();
    const id = S.queue[0];
    S.current = S.qs[id];
    S.answer = null;
    S.phase = "answer";
    foot.className = "lesson-foot";
    fb.hidden = true;
    skipBtn.hidden = false;
    checkBtn.textContent = "Kiểm tra";
    checkBtn.className = "btn btn-green";
    checkBtn.disabled = true;
    render(S.current, S.seen.has(id));
    S.seen.add(id);
  }

  function render(q, redo) {
    stage.innerHTML = "";
    const wrap = el("div", "q-wrap q-anim");
    wrap.appendChild(el("div", "q-kicker" + (redo ? " redo" : ""), redo ? "Ôn lại lỗi sai" : KICKER[q.type]));
    wrap.appendChild(el("div", "q-title md", md(q.prompt)));

    if (q.type === "mcq") renderMcq(q, wrap);
    else if (q.type === "fill") renderFill(q, wrap);
    else renderArrange(q, wrap);

    stage.appendChild(wrap);
    hl(wrap);
    const input = wrap.querySelector(".blank");
    if (input) input.focus();
  }

  function codeBlock(code) {
    return '<pre><code class="language-python">' + esc(code) + "</code></pre>";
  }

  function renderMcq(q, wrap) {
    if (q.code) wrap.appendChild(el("div", "md", codeBlock(q.code)));
    const list = el("div", "options");
    q.options.forEach((opt, i) => {
      const b = el("button", "option");
      b.type = "button";
      b.innerHTML = '<span class="key">' + (i + 1) + '</span><span class="opt-body md">' + md(opt) + "</span>";
      b.addEventListener("click", () => selectOption(i));
      list.appendChild(b);
    });
    wrap.appendChild(list);
    S.view = { options: list };
  }

  function selectOption(i) {
    if (S.phase !== "answer" || !S.view.options) return;
    const buttons = S.view.options.children;
    if (i >= buttons.length) return;
    [...buttons].forEach((b, j) => b.classList.toggle("selected", i === j));
    S.answer = i;
    checkBtn.disabled = false;
    Sound.play("tap");
  }

  function renderFill(q, wrap) {
    const [before, after = ""] = q.code.split("____");
    const pre = el("pre");
    const code = el("code", "code-fill hljs", hlText(before));
    code.dataset.hl = "1";
    const input = el("input", "blank");
    input.setAttribute("autocomplete", "off");
    input.setAttribute("autocapitalize", "off");
    input.setAttribute("spellcheck", "false");
    input.setAttribute("aria-label", "Phần code còn thiếu");
    input.size = 4;
    input.addEventListener("input", () => {
      input.size = Math.max(4, input.value.length + 1);
      S.answer = input.value.trim() ? input.value : null;
      checkBtn.disabled = S.answer === null;
    });
    code.appendChild(input);
    code.insertAdjacentHTML("beforeend", hlText(after));
    pre.appendChild(code);
    wrap.appendChild(pre);
    wrap.appendChild(el("div", "hint", "Gõ phần code còn thiếu rồi nhấn Enter."));
    S.view = { input };
  }

  function renderArrange(q, wrap) {
    if (q.code) wrap.appendChild(el("div", "md", codeBlock(q.code)));
    const area = el("div", "answer-area" + (q.lines ? " lines" : ""));
    const bank = el("div", "bank" + (q.lines ? " lines" : ""));
    const picked = [];
    const bankChips = q.tokens.map((t, i) => {
      const b = el("button", "chip");
      b.type = "button";
      b.textContent = t;
      b.addEventListener("click", () => {
        if (S.phase !== "answer" || b.classList.contains("used")) return;
        b.classList.add("used");
        picked.push(i);
        draw();
        Sound.play("tap");
      });
      bank.appendChild(b);
      return b;
    });
    function draw() {
      area.innerHTML = "";
      picked.forEach((idx, pos) => {
        const c = el("button", "chip");
        c.type = "button";
        c.textContent = q.tokens[idx];
        c.addEventListener("click", () => {
          if (S.phase !== "answer") return;
          picked.splice(pos, 1);
          bankChips[idx].classList.remove("used");
          draw();
        });
        area.appendChild(c);
      });
      S.answer = picked.length ? picked.map((i) => q.tokens[i]) : null;
      checkBtn.disabled = S.answer === null;
    }
    wrap.appendChild(area);
    wrap.appendChild(bank);
    S.view = { area, bank, picked, undo: () => { if (picked.length) { bankChips[picked.pop()].classList.remove("used"); draw(); } } };
  }

  // ------------------------------------------------------------ kiểm tra đáp án
  async function submit(answer) {
    if (S.busy || S.phase !== "answer") return;
    S.busy = true;
    checkBtn.disabled = true;
    skipBtn.disabled = true;
    try {
      const r = await api("/api/runs/" + S.runId + "/check", { question_id: S.current.id, answer });
      showFeedback(r);
    } catch (e) {
      if (e.body && e.body.error === "no_hearts") openTemplate("tpl-hearts", { closable: false });
      else showError("Không gửi được đáp án. Kiểm tra kết nối rồi thử lại.");
      checkBtn.disabled = S.answer === null;
    } finally {
      S.busy = false;
      skipBtn.disabled = false;
    }
  }

  function lockView() {
    stage.querySelectorAll("button, input").forEach((n) => (n.disabled = true));
  }

  function markView(r) {
    const q = S.current, v = S.view;
    if (q.type === "mcq") {
      const buttons = v.options.children;
      if (S.answer !== null && buttons[S.answer]) buttons[S.answer].classList.add(r.correct ? "correct" : "wrong");
      if (!r.correct && r.solution && buttons[r.solution.index]) buttons[r.solution.index].classList.add("correct");
      [...buttons].forEach((b) => b.classList.remove("selected"));
    } else if (q.type === "fill") {
      v.input.classList.add(r.correct ? "ok" : "bad");
    } else {
      v.area.classList.add(r.correct ? "ok" : "bad");
    }
  }

  function showFeedback(r) {
    S.phase = "feedback";
    const q = S.current;
    lockView();
    markView(r);
    $("fb-explain").innerHTML = r.explanation ? md(r.explanation) : "";

    if (r.correct) {
      S.solved.add(q.id);
      S.queue.shift();
      S.combo += 1;
      Sound.play("correct");
      foot.classList.add("correct");
      $("fb-badge").innerHTML = iconSvg("check");
      $("fb-title").textContent = PRAISE[(Math.random() * PRAISE.length) | 0];
      $("fb-answer").innerHTML = "";
      checkBtn.className = "btn btn-green";
      checkBtn.textContent = "Tiếp tục";
      if (S.combo >= 3) showCombo(S.combo);
    } else {
      S.queue.push(S.queue.shift());
      S.combo = 0;
      Sound.play("wrong");
      foot.classList.add("wrong");
      $("fb-badge").innerHTML = iconSvg("close");
      $("fb-title").textContent = S.answer === null ? "Đã bỏ qua" : "Chưa đúng rồi";
      $("fb-answer").innerHTML = "<div><b>Đáp án đúng:</b></div>" + md(r.solution.text);
      checkBtn.className = "btn btn-red";
      checkBtn.textContent = "Đã hiểu";
      if (CFG.mode === "lesson") {
        setHearts(r.hearts, true);
        if (r.hearts <= 0) S.outOfHearts = true;
      }
    }
    hl(fb);
    fb.hidden = false;
    skipBtn.hidden = true;
    checkBtn.disabled = false;
    updateProgress();
  }

  function showCombo(n) {
    comboEl.textContent = n + " câu đúng liên tiếp!";
    comboEl.hidden = false;
    clearTimeout(showCombo.t);
    showCombo.t = setTimeout(() => (comboEl.hidden = true), 1800);
  }

  function onMainButton() {
    if (S.phase === "feedback") {
      if (S.outOfHearts) return openTemplate("tpl-hearts", { closable: false });
      return next();
    }
    if (S.answer !== null) submit(S.answer);
  }

  // ------------------------------------------------------------ hoàn thành
  async function finish() {
    if (S.finished) return;
    S.finished = true;
    checkBtn.disabled = true;
    let r;
    try {
      r = await api("/api/runs/" + S.runId + "/finish");
    } catch (e) {
      S.finished = false;
      return showError("Không lưu được kết quả. Hãy thử lại!");
    }
    const subs = [];
    if (CFG.mode === "practice") subs.push("Bạn được thêm 1 tim. Ôn tập đều đặn giúp nhớ lâu hơn!");
    else if (r.perfect) subs.push("Không sai câu nào, bạn được thưởng thêm 5 XP!");
    if (r.xp_today >= r.daily_goal && r.xp_today - r.xp < r.daily_goal) subs.push("Bạn đã đạt mục tiêu hôm nay!");
    $("done-title").textContent = r.perfect ? "Hoàn hảo!" : (CFG.mode === "practice" ? "Luyện tập xong!" : "Hoàn thành bài học!");
    $("done-sub").textContent = subs.join(" ");
    if (r.streak_extended) {
      const banner = $("done-streak");
      banner.querySelector("span").textContent = "Chuỗi " + r.streak + " ngày!";
      banner.hidden = false;
    }
    $("done-acc").textContent = r.accuracy + "%";
    $("done-acc-label").textContent = r.accuracy === 100 ? "Hoàn hảo" : "Chính xác";
    $("done-time").textContent = fmtTime(r.duration);
    $("complete").hidden = false;
    countUp($("done-xp"), r.xp);
    Sound.play("finish");
    confetti();
    $("done-continue").focus();
  }

  function countUp(node, target) {
    const t0 = performance.now();
    (function step(now) {
      const p = Math.min(1, (now - t0) / 700);
      node.textContent = Math.round(target * p);
      if (p < 1) requestAnimationFrame(step);
    })(t0);
  }

  // ------------------------------------------------------------ sự kiện
  checkBtn.addEventListener("click", onMainButton);
  skipBtn.addEventListener("click", () => { S.answer = null; submit(null); });
  $("quit").addEventListener("click", () => {
    if (!S.runId || S.finished) location.href = CFG.backUrl;
    else openTemplate("tpl-quit");
  });

  document.addEventListener("keydown", (e) => {
    if (!$("modal").hidden) return;
    if (!$("complete").hidden) {
      if (e.key === "Enter") $("done-continue").click();
      return;
    }
    const typing = e.target.tagName === "INPUT";
    if (e.key === "Enter") {
      e.preventDefault();
      if (!checkBtn.disabled) onMainButton();
    } else if (S.phase === "answer" && S.current && S.current.type === "mcq" && !typing && /^[1-9]$/.test(e.key)) {
      selectOption(Number(e.key) - 1);
    } else if (S.phase === "answer" && S.current && S.current.type === "arrange" && e.key === "Backspace" && !typing) {
      e.preventDefault();
      S.view.undo();
    }
  });

  start();
})();
