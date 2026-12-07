(() => {
  "use strict";

  const KEYS = {
    DONE: "isr_rev_done_v1",
    LAST: "isr_rev_last_v1",
    FONT: "isr_rev_font_v1",
    THEME: "isr_rev_theme_v1",
    VIEW: "isr_rev_view_v1",
  };

  const THEMES = ["dark", "oled", "warm", "light"];
  const THEME_LABELS = { dark: "Dark", oled: "OLED", warm: "Warm", light: "Light" };
  const FONT_MIN = 13;
  const FONT_MAX = 21;

  const state = {
    units: [],
    flatTopics: [],
    topicMap: new Map(),
    currentIdx: 0,
    doneSet: new Set(),
    expandedUnits: new Set(),
    searchQuery: "",
    fontSize: 15.5,
    theme: "dark",
    viewMode: "topic", // 'topic' | 'unit'
    recallMode: false,
  };

  // DOM References
  const elSidebar = document.getElementById("sidebar");
  const elBackdrop = document.getElementById("sidebarBackdrop");
  const elSidebarToggle = document.getElementById("sidebarToggleBtn");
  const elMobileClose = document.getElementById("mobileCloseBtn");
  const elUnitNav = document.getElementById("unitNav");
  const elProgressText = document.getElementById("progressText");
  const elProgressFill = document.getElementById("progressFill");
  const elResetProgressBtn = document.getElementById("resetProgressBtn");
  const elResetConfirmBar = document.getElementById("resetConfirmBar");
  const elResetConfirmMsg = document.getElementById("resetConfirmMsg");
  const elResetUnitBtn = document.getElementById("resetUnitBtn");
  const elResetAllBtn = document.getElementById("resetAllBtn");
  const elResetCancelBtn = document.getElementById("resetCancelBtn");
  const elSearchInput = document.getElementById("searchInput");
  const elSearchKbd = document.getElementById("searchKbd");
  const elSearchStatus = document.getElementById("searchStatus");
  const elBreadcrumb = document.getElementById("breadcrumb");
  const elViewModeBtn = document.getElementById("viewModeBtn");
  const elRecallModeBtn = document.getElementById("recallModeBtn");
  const elFontDec = document.getElementById("fontDecBtn");
  const elFontInc = document.getElementById("fontIncBtn");
  const elThemeBtn = document.getElementById("themeToggleBtn");
  const elPrevBtn = document.getElementById("prevBtn");
  const elNextBtn = document.getElementById("nextBtn");
  const elMainScroll = document.getElementById("mainScroll");
  const elReader = document.getElementById("readerContainer");
  const elMiniTocHeader = document.getElementById("miniTocHeader");
  const elMiniTocList = document.getElementById("miniTocList");

  function hexToRgba(hex, alpha) {
    const clean = hex.replace("#", "");
    const num = parseInt(clean, 16);
    return `rgba(${(num >> 16) & 255}, ${(num >> 8) & 255}, ${num & 255}, ${alpha})`;
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function loadPreferences() {
    try {
      const saved = JSON.parse(localStorage.getItem(KEYS.DONE) || "[]");
      if (Array.isArray(saved)) state.doneSet = new Set(saved);
    } catch {
      state.doneSet = new Set();
    }

    const savedFont = parseFloat(localStorage.getItem(KEYS.FONT) || "15.5");
    if (!Number.isNaN(savedFont)) {
      state.fontSize = Math.min(FONT_MAX, Math.max(FONT_MIN, savedFont));
    }
    applyFontSize();

    const savedTheme = localStorage.getItem(KEYS.THEME) || "dark";
    state.theme = THEMES.includes(savedTheme) ? savedTheme : "dark";
    applyTheme();

    const savedView = localStorage.getItem(KEYS.VIEW) || "topic";
    state.viewMode = savedView === "unit" ? "unit" : "topic";
    updateViewModeButton();
  }

  function applyFontSize() {
    document.documentElement.style.setProperty("--font-size-base", `${state.fontSize}px`);
    localStorage.setItem(KEYS.FONT, String(state.fontSize));
  }

  function applyTheme() {
    document.documentElement.setAttribute("data-theme", state.theme);
    elThemeBtn.textContent = THEME_LABELS[state.theme] || "Dark";
    localStorage.setItem(KEYS.THEME, state.theme);
  }

  function updateViewModeButton() {
    if (state.viewMode === "unit") {
      elViewModeBtn.textContent = "Topic View";
      elViewModeBtn.classList.add("is-active");
    } else {
      elViewModeBtn.textContent = "Full Unit";
      elViewModeBtn.classList.remove("is-active");
    }
  }

  function saveDone() {
    localStorage.setItem(KEYS.DONE, JSON.stringify([...state.doneSet]));
  }

  function updateProgressUI() {
    const total = state.flatTopics.length;
    const done = [...state.doneSet].filter((id) => state.topicMap.has(id)).length;
    const pct = total > 0 ? Math.round((done / total) * 100) : 0;
    elProgressText.textContent = `${done} / ${total} revised`;
    elProgressFill.style.width = `${pct}%`;
    const track = elProgressFill.parentElement;
    if (track) track.setAttribute("aria-valuenow", String(pct));

    elResetProgressBtn.disabled = done === 0;
    if (done === 0) elResetConfirmBar.hidden = true;
  }

  function openResetConfirm() {
    const done = [...state.doneSet].filter((id) => state.topicMap.has(id)).length;
    if (done === 0) return;

    if (!elResetConfirmBar.hidden) {
      elResetConfirmBar.hidden = true;
      return;
    }

    const activeTopic = state.flatTopics[state.currentIdx];
    const currentUnit = activeTopic ? state.units.find((u) => u.id === activeTopic.unitId) : null;
    const doneInUnit = currentUnit ? currentUnit.topics.filter((t) => state.doneSet.has(t.id)).length : 0;

    elResetConfirmMsg.textContent = `Refresh checklist (${done} revised)?`;
    if (currentUnit) {
      elResetUnitBtn.textContent = `${currentUnit.roman} (${doneInUnit})`;
      elResetUnitBtn.disabled = doneInUnit === 0;
    } else {
      elResetUnitBtn.disabled = true;
    }
    elResetConfirmBar.hidden = false;
  }

  function resetCurrentUnitChecklist() {
    const activeTopic = state.flatTopics[state.currentIdx];
    const currentUnit = activeTopic ? state.units.find((u) => u.id === activeTopic.unitId) : null;
    if (!currentUnit) return;
    currentUnit.topics.forEach((t) => state.doneSet.delete(t.id));
    saveDone();
    elResetConfirmBar.hidden = true;
    renderSidebar();
    updateFooterState();
  }

  function resetAllChecklist() {
    state.doneSet.clear();
    saveDone();
    elResetConfirmBar.hidden = true;
    renderSidebar();
    updateFooterState();
  }

  function matchesSearch(topic, tokens) {
    if (!tokens.length) return true;
    const hay = topic.plain.toLowerCase();
    return tokens.every((tok) => hay.includes(tok));
  }

  function renderSidebar() {
    const q = state.searchQuery.trim().toLowerCase();
    const tokens = q ? q.split(/\s+/).filter(Boolean) : [];
    const activeTopic = state.flatTopics[state.currentIdx];

    elUnitNav.innerHTML = "";
    let matchCount = 0;
    let unitMatches = 0;

    state.units.forEach((unit) => {
      const visible = unit.topics.filter((t) => matchesSearch(t, tokens));
      if (tokens.length && visible.length === 0) return;
      if (tokens.length) {
        matchCount += visible.length;
        unitMatches += 1;
      }

      const isOpen = tokens.length > 0 || state.expandedUnits.has(unit.id);
      const doneInUnit = unit.topics.filter((t) => state.doneSet.has(t.id)).length;

      const groupEl = document.createElement("div");
      groupEl.className = `unit-group${isOpen ? " open" : ""}`;
      groupEl.style.setProperty("--u-color", unit.accent);

      const headerBtn = document.createElement("button");
      headerBtn.type = "button";
      headerBtn.className = "unit-header";
      headerBtn.innerHTML = `
        <div class="unit-header-left">
          <span class="unit-roman">${escapeHtml(unit.roman)}</span>
          <span class="unit-name">${escapeHtml(unit.title)}</span>
        </div>
        <div class="unit-header-right">
          <span class="unit-pill">${doneInUnit}/${unit.topics.length}</span>
          <span class="unit-chevron" aria-hidden="true">&#9656;</span>
        </div>
      `;
      headerBtn.addEventListener("click", () => {
        if (state.expandedUnits.has(unit.id)) state.expandedUnits.delete(unit.id);
        else state.expandedUnits.add(unit.id);
        groupEl.classList.toggle("open");
      });

      const topicsWrap = document.createElement("div");
      topicsWrap.className = "unit-topics";

      visible.forEach((topic) => {
        const isActive =
          activeTopic &&
          (state.viewMode === "unit" ? activeTopic.unitId === unit.id && activeTopic.id === topic.id : activeTopic.id === topic.id);
        const isChecked = state.doneSet.has(topic.id);

        const row = document.createElement("div");
        row.className = `topic-item${isActive ? " active" : ""}`;
        if (isActive) row.id = "activeSidebarItem";

        const chk = document.createElement("button");
        chk.type = "button";
        chk.className = `topic-check${isChecked ? " checked" : ""}`;
        chk.setAttribute("aria-label", `Mark ${topic.title} as revised`);
        chk.innerHTML = isChecked ? "&#10003;" : "";
        chk.addEventListener("click", (e) => {
          e.stopPropagation();
          toggleTopicDone(topic.id);
        });

        const link = document.createElement("button");
        link.type = "button";
        link.className = "topic-link";
        link.innerHTML = `<span class="topic-num">${topic.num}</span><span>${escapeHtml(topic.title)}</span>`;

        row.addEventListener("click", () => {
          navigateToTopic(topic.id);
          closeMobileSidebar();
        });

        row.appendChild(chk);
        row.appendChild(link);
        topicsWrap.appendChild(row);
      });

      groupEl.appendChild(headerBtn);
      groupEl.appendChild(topicsWrap);
      elUnitNav.appendChild(groupEl);
    });

    if (tokens.length) {
      elSearchStatus.hidden = false;
      elSearchStatus.textContent =
        matchCount > 0
          ? `${matchCount} matching topic${matchCount === 1 ? "" : "s"} across ${unitMatches} unit${unitMatches === 1 ? "" : "s"}`
          : `No points match "${state.searchQuery.trim()}"`;
    } else {
      elSearchStatus.hidden = true;
    }

    updateProgressUI();
  }

  function toggleTopicDone(topicId) {
    if (state.doneSet.has(topicId)) state.doneSet.delete(topicId);
    else state.doneSet.add(topicId);
    saveDone();
    renderSidebar();
    updateFooterState();
  }

  function renderBlockHtml(blk, anchorId) {
    const label = escapeHtml(blk.label || "");

    if (blk.kind === "flow") {
      const stepsHtml = blk.steps
        .map(
          (st, i) =>
            `<span class="flow-step recall-target"><span class="flow-step-idx">${i + 1}</span><span>${escapeHtml(st)}</span></span>` +
            (i < blk.steps.length - 1 ? '<span class="flow-arrow" aria-hidden="true">&rarr;</span>' : "")
        )
        .join("");
      return `
        <section class="rev-card" id="${anchorId}">
          <div class="rev-card-header">
            <span class="rev-card-title">${label}</span>
            <span class="rev-count-badge">${blk.steps.length} steps</span>
          </div>
          <div class="flow-chain">${stepsHtml}</div>
        </section>
      `;
    }

    if (blk.kind === "pros" || blk.kind === "cons") {
      const cls = blk.kind === "pros" ? "rev-card-pros" : "rev-card-cons";
      const icon = blk.kind === "pros" ? "+" : "!";
      const itemsHtml = blk.items
        .map(
          (it) =>
            `<li class="point-item recall-target"><span class="point-icon">${icon}</span><span>${escapeHtml(it)}</span></li>`
        )
        .join("");
      return `
        <section class="rev-card ${cls}" id="${anchorId}">
          <div class="rev-card-header">
            <span class="rev-card-title">${label}</span>
            <span class="rev-count-badge">${blk.items.length} pts</span>
          </div>
          <ul class="point-list">${itemsHtml}</ul>
        </section>
      `;
    }

    if (blk.kind === "tags") {
      const pillsHtml = blk.items
        .map((it) => `<span class="tag-pill recall-target">${escapeHtml(it)}</span>`)
        .join("");
      return `
        <section class="rev-card" id="${anchorId}">
          <div class="rev-card-header">
            <span class="rev-card-title">${label}</span>
            <span class="rev-count-badge">${blk.items.length} pts</span>
          </div>
          <div class="tags-grid">${pillsHtml}</div>
        </section>
      `;
    }

    if (blk.kind === "mnemonic") {
      return `
        <section class="rev-card rev-card-mnemonic" id="${anchorId}">
          <div class="rev-card-header">
            <span class="rev-card-title">${label}</span>
          </div>
          <div class="mnemonic-box">
            <span class="mnemonic-code">${escapeHtml(blk.code)}</span>
            <span class="mnemonic-exp recall-target">${escapeHtml(blk.expansion)}</span>
          </div>
        </section>
      `;
    }

    if (blk.kind === "formulas") {
      const rowsHtml = blk.items
        .map(
          (f) => `
          <div class="formula-row">
            <div class="formula-name">${escapeHtml(f.name)}</div>
            <div class="formula-tex recall-target">$$${escapeHtml(f.tex)}$$</div>
          </div>`
        )
        .join("");
      return `
        <section class="rev-card" id="${anchorId}">
          <div class="rev-card-header">
            <span class="rev-card-title">${label}</span>
            <span class="rev-count-badge">${blk.items.length} formulas</span>
          </div>
          <div class="formulas-list">${rowsHtml}</div>
        </section>
      `;
    }

    if (blk.kind === "table") {
      const ths = blk.headers.map((h) => `<th>${escapeHtml(h)}</th>`).join("");
      const trs = blk.rows
        .map(
          (r) =>
            `<tr>${r
              .map((c, ci) => `<td class="${ci > 0 ? "recall-target" : ""}">${escapeHtml(c)}</td>`)
              .join("")}</tr>`
        )
        .join("");
      return `
        <section class="rev-card" id="${anchorId}">
          <div class="rev-card-header">
            <span class="rev-card-title">${label}</span>
            <span class="rev-count-badge">${blk.rows.length} rows</span>
          </div>
          <div class="table-wrap">
            <table class="rev-table">
              <thead><tr>${ths}</tr></thead>
              <tbody>${trs}</tbody>
            </table>
          </div>
        </section>
      `;
    }

    return "";
  }

  function renderMath() {
    if (typeof window.renderMathInElement === "function") {
      window.renderMathInElement(elReader, {
        delimiters: [
          { left: "$$", right: "$$", display: true },
          { left: "\\(", right: "\\)", display: false },
        ],
        throwOnError: false,
      });
    } else {
      window.setTimeout(renderMath, 120);
    }
  }

  function renderMiniToc(items, headerText) {
    elMiniTocHeader.textContent = headerText;
    elMiniTocList.innerHTML = "";
    items.forEach((item, i) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = `toc-link${i === 0 ? " active" : ""}`;
      btn.dataset.target = item.id;
      btn.textContent = item.text;
      btn.addEventListener("click", () => {
        const el = document.getElementById(item.id);
        if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
      });
      elMiniTocList.appendChild(btn);
    });
  }

  function updateScrollSpy() {
    const links = elMiniTocList.querySelectorAll(".toc-link");
    if (!links.length) return;
    const selector = state.viewMode === "unit" ? ".unit-topic-heading" : ".rev-card";
    const targets = elReader.querySelectorAll(selector);
    if (!targets.length) return;

    const scrollTop = elMainScroll.scrollTop;
    let activeId = targets[0].id;
    targets.forEach((el) => {
      if (el.offsetTop - 95 <= scrollTop) activeId = el.id;
    });
    links.forEach((l) => l.classList.toggle("active", l.dataset.target === activeId));
  }

  function updateFooterState() {
    const topic = state.flatTopics[state.currentIdx];
    const nextBtn = document.getElementById("footerNextBtn");
    if (!topic || !nextBtn) return;

    if (state.viewMode === "unit") {
      const unit = state.units.find((u) => u.id === topic.unitId);
      const allUnitDone = unit ? unit.topics.every((t) => state.doneSet.has(t.id)) : false;
      const lbl = nextBtn.querySelector(".footer-card-label");
      if (lbl) lbl.innerHTML = allUnitDone ? `${escapeHtml(unit.roman)} Revised &#10003;` : `Mark All ${escapeHtml(unit.roman)} Revised &#10003;`;
      return;
    }

    const isDone = state.doneSet.has(topic.id);
    const nextTopic = state.flatTopics[state.currentIdx + 1];
    const lbl = nextBtn.querySelector(".footer-card-label");
    if (lbl) {
      if (nextTopic) {
        lbl.innerHTML = isDone ? "Revised &#10003; &amp; Next &rarr;" : "Mark Revised &amp; Next &rarr;";
      } else {
        lbl.innerHTML = isDone ? "All Topics Revised &#10003;" : "Mark Final Topic Revised &#10003;";
      }
    }
  }

  function renderCurrentView(updateHash = true) {
    const topic = state.flatTopics[state.currentIdx];
    if (!topic) return;

    state.expandedUnits.add(topic.unitId);
    localStorage.setItem(KEYS.LAST, topic.id);
    if (elResetConfirmBar) elResetConfirmBar.hidden = true;

    if (updateHash && window.location.hash !== `#${topic.id}`) {
      history.replaceState(null, "", `#${topic.id}`);
    }

    const rootStyle = document.documentElement.style;
    rootStyle.setProperty("--unit-accent", topic.unitAccent);
    rootStyle.setProperty("--unit-accent-soft", hexToRgba(topic.unitAccent, 0.14));
    rootStyle.setProperty("--unit-accent-glow", hexToRgba(topic.unitAccent, 0.32));

    const recallBanner = state.recallMode
      ? `<div class="recall-banner">Recall Blur active — hover or click any blurred item to reveal it and test your memory.</div>`
      : "";

    if (state.viewMode === "unit") {
      const unitIdx = state.units.findIndex((u) => u.id === topic.unitId);
      const unit = state.units[unitIdx];
      const prevUnit = unitIdx > 0 ? state.units[unitIdx - 1] : null;
      const nextUnit = unitIdx < state.units.length - 1 ? state.units[unitIdx + 1] : null;

      document.title = `${unit.roman}: ${unit.title} — ISR Revision Points`;
      elBreadcrumb.innerHTML = `${escapeHtml(unit.roman)} &mdash; <strong>${escapeHtml(unit.title)}</strong> (Full Unit Sheet)`;
      elPrevBtn.disabled = !prevUnit;
      elNextBtn.disabled = !nextUnit;

      const sectionsHtml = unit.topics
        .map((t) => {
          const cards = t.blocks.map((b, bi) => renderBlockHtml(b, `blk-${t.num}-${bi}`)).join("");
          return `
            <section class="unit-topic-section">
              <h2 class="unit-topic-heading" id="utopic-${t.num}">
                <span class="unit-topic-num">${t.num}</span>
                <span>${escapeHtml(t.title)}</span>
              </h2>
              <div class="rev-cards-grid">${cards}</div>
            </section>
          `;
        })
        .join("");

      const allUnitDone = unit.topics.every((t) => state.doneSet.has(t.id));
      elReader.innerHTML = `
        <header class="topic-header">
          <div class="topic-meta-row">
            <span class="topic-badge">${escapeHtml(unit.roman.toUpperCase())} &bull; ${unit.topics.length} TOPICS</span>
            <span class="topic-unit-label">Full Unit Revision Sheet</span>
          </div>
          <h1 class="topic-title">${escapeHtml(unit.title)}</h1>
          ${recallBanner}
        </header>
        ${sectionsHtml}
        <footer class="topic-footer">
          <button id="footerPrevBtn" type="button" class="footer-card" ${prevUnit ? "" : "disabled"}>
            <span class="footer-card-label">&larr; Previous Unit</span>
            <span class="footer-card-title">${prevUnit ? `${escapeHtml(prevUnit.roman)}: ${escapeHtml(prevUnit.title)}` : "Start of Syllabus"}</span>
          </button>
          <button id="footerNextBtn" type="button" class="footer-card footer-card-next">
            <span class="footer-card-label">${allUnitDone ? `${escapeHtml(unit.roman)} Revised &#10003;` : `Mark All ${escapeHtml(unit.roman)} Revised &#10003;`}</span>
            <span class="footer-card-title">${nextUnit ? `Next: ${escapeHtml(nextUnit.roman)}` : "All 6 Units Complete"}</span>
          </button>
        </footer>
      `;

      const fPrev = document.getElementById("footerPrevBtn");
      if (fPrev && prevUnit) fPrev.addEventListener("click", () => navigateToTopic(prevUnit.topics[0].id));

      const fNext = document.getElementById("footerNextBtn");
      if (fNext) {
        fNext.addEventListener("click", () => {
          unit.topics.forEach((t) => state.doneSet.add(t.id));
          saveDone();
          if (nextUnit) navigateToTopic(nextUnit.topics[0].id);
          else {
            renderSidebar();
            updateFooterState();
          }
        });
      }

      renderMiniToc(
        unit.topics.map((t) => ({ id: `utopic-${t.num}`, text: `${t.num}. ${t.title}` })),
        `${unit.roman.toUpperCase()} TOPICS`
      );
    } else {
      const prevTopic = state.currentIdx > 0 ? state.flatTopics[state.currentIdx - 1] : null;
      const nextTopic = state.currentIdx < state.flatTopics.length - 1 ? state.flatTopics[state.currentIdx + 1] : null;

      document.title = `${topic.title} — ISR Revision Points`;
      elBreadcrumb.innerHTML = `${escapeHtml(topic.unitRoman)} &rsaquo; <strong>${topic.num}. ${escapeHtml(topic.title)}</strong>`;
      elPrevBtn.disabled = !prevTopic;
      elNextBtn.disabled = !nextTopic;

      const cardsHtml = topic.blocks.map((b, bi) => renderBlockHtml(b, `sec-${bi}`)).join("");
      const isDone = state.doneSet.has(topic.id);
      const nextLbl = nextTopic
        ? isDone
          ? "Revised &#10003; &amp; Next &rarr;"
          : "Mark Revised &amp; Next &rarr;"
        : isDone
        ? "All Topics Revised &#10003;"
        : "Mark Final Topic Revised &#10003;";

      elReader.innerHTML = `
        <header class="topic-header">
          <div class="topic-meta-row">
            <span class="topic-badge">${escapeHtml(topic.unitRoman.toUpperCase())} &bull; POINT ${topic.num}</span>
            <span class="topic-unit-label">${escapeHtml(topic.unitTitle)}</span>
          </div>
          <h1 class="topic-title">${escapeHtml(topic.title)}</h1>
          ${recallBanner}
        </header>
        <div class="rev-cards-grid">${cardsHtml}</div>
        <footer class="topic-footer">
          <button id="footerPrevBtn" type="button" class="footer-card" ${prevTopic ? "" : "disabled"}>
            <span class="footer-card-label">&larr; Previous Topic</span>
            <span class="footer-card-title">${prevTopic ? `${prevTopic.num}. ${escapeHtml(prevTopic.title)}` : "Start of Course"}</span>
          </button>
          <button id="footerNextBtn" type="button" class="footer-card footer-card-next">
            <span class="footer-card-label">${nextLbl}</span>
            <span class="footer-card-title">${nextTopic ? `${nextTopic.num}. ${escapeHtml(nextTopic.title)}` : "Finish All 6 Units"}</span>
          </button>
        </footer>
      `;

      const fPrev = document.getElementById("footerPrevBtn");
      if (fPrev && prevTopic) fPrev.addEventListener("click", () => loadTopicByIndex(state.currentIdx - 1));

      const fNext = document.getElementById("footerNextBtn");
      if (fNext) {
        fNext.addEventListener("click", () => {
          state.doneSet.add(topic.id);
          saveDone();
          if (nextTopic) loadTopicByIndex(state.currentIdx + 1);
          else {
            renderSidebar();
            updateFooterState();
          }
        });
      }

      renderMiniToc(
        topic.blocks.map((b, bi) => ({ id: `sec-${bi}`, text: b.label })),
        "ON THIS TOPIC"
      );
    }

    // Wire click-to-reveal in Recall Blur mode
    elReader.querySelectorAll(".recall-target").forEach((el) => {
      el.addEventListener("click", () => {
        if (state.recallMode) el.classList.toggle("revealed");
      });
    });

    renderSidebar();
    elMainScroll.scrollTop = 0;
    const activeRow = document.getElementById("activeSidebarItem");
    if (activeRow) activeRow.scrollIntoView({ block: "nearest" });
    renderMath();
  }

  function loadTopicByIndex(idx, updateHash = true) {
    if (idx < 0 || idx >= state.flatTopics.length) return;
    state.currentIdx = idx;
    renderCurrentView(updateHash);
  }

  function navigateToTopic(topicId) {
    const idx = state.topicMap.get(topicId);
    if (typeof idx === "number") loadTopicByIndex(idx);
  }

  function isMobileViewport() {
    return window.matchMedia("(max-width: 780px)").matches;
  }

  function closeMobileSidebar() {
    elSidebar.classList.remove("mobile-open");
    elBackdrop.classList.remove("visible");
  }

  function toggleSidebar() {
    if (isMobileViewport()) {
      const opening = !elSidebar.classList.contains("mobile-open");
      elSidebar.classList.toggle("mobile-open", opening);
      elBackdrop.classList.toggle("visible", opening);
    } else {
      elSidebar.classList.toggle("collapsed");
    }
  }

  function bindEvents() {
    elSidebarToggle.addEventListener("click", toggleSidebar);
    elMobileClose.addEventListener("click", closeMobileSidebar);
    elBackdrop.addEventListener("click", closeMobileSidebar);

    elResetProgressBtn.addEventListener("click", openResetConfirm);
    elResetUnitBtn.addEventListener("click", resetCurrentUnitChecklist);
    elResetAllBtn.addEventListener("click", resetAllChecklist);
    elResetCancelBtn.addEventListener("click", () => {
      elResetConfirmBar.hidden = true;
    });

    elViewModeBtn.addEventListener("click", () => {
      state.viewMode = state.viewMode === "topic" ? "unit" : "topic";
      localStorage.setItem(KEYS.VIEW, state.viewMode);
      updateViewModeButton();
      renderCurrentView(false);
    });

    elRecallModeBtn.addEventListener("click", () => {
      state.recallMode = !state.recallMode;
      document.body.classList.toggle("recall-mode", state.recallMode);
      elRecallModeBtn.classList.toggle("is-active", state.recallMode);
      renderCurrentView(false);
    });

    elFontDec.addEventListener("click", () => {
      state.fontSize = Math.max(FONT_MIN, state.fontSize - 1);
      applyFontSize();
    });
    elFontInc.addEventListener("click", () => {
      state.fontSize = Math.min(FONT_MAX, state.fontSize + 1);
      applyFontSize();
    });

    elThemeBtn.addEventListener("click", () => {
      const next = (THEMES.indexOf(state.theme) + 1) % THEMES.length;
      state.theme = THEMES[next];
      applyTheme();
    });

    elPrevBtn.addEventListener("click", () => {
      if (state.viewMode === "unit") {
        const curTopic = state.flatTopics[state.currentIdx];
        const ui = state.units.findIndex((u) => u.id === curTopic.unitId);
        if (ui > 0) navigateToTopic(state.units[ui - 1].topics[0].id);
      } else {
        loadTopicByIndex(state.currentIdx - 1);
      }
    });

    elNextBtn.addEventListener("click", () => {
      if (state.viewMode === "unit") {
        const curTopic = state.flatTopics[state.currentIdx];
        const ui = state.units.findIndex((u) => u.id === curTopic.unitId);
        if (ui < state.units.length - 1) navigateToTopic(state.units[ui + 1].topics[0].id);
      } else {
        loadTopicByIndex(state.currentIdx + 1);
      }
    });

    elSearchInput.addEventListener("input", () => {
      state.searchQuery = elSearchInput.value;
      elSearchKbd.style.display = state.searchQuery ? "none" : "";
      renderSidebar();
    });

    let spyQueued = false;
    elMainScroll.addEventListener("scroll", () => {
      if (!spyQueued) {
        spyQueued = true;
        requestAnimationFrame(() => {
          updateScrollSpy();
          spyQueued = false;
        });
      }
    });

    window.addEventListener("hashchange", () => {
      const hashId = window.location.hash.replace(/^#/, "");
      if (state.topicMap.has(hashId)) loadTopicByIndex(state.topicMap.get(hashId), false);
    });

    document.addEventListener("keydown", (e) => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        if (isMobileViewport()) {
          elSidebar.classList.add("mobile-open");
          elBackdrop.classList.add("visible");
        } else {
          elSidebar.classList.remove("collapsed");
        }
        elSearchInput.focus();
        elSearchInput.select();
        return;
      }

      if (e.key === "Escape") {
        if (!elResetConfirmBar.hidden) elResetConfirmBar.hidden = true;
        else closeMobileSidebar();
        return;
      }

      const activeTag = (document.activeElement && document.activeElement.tagName) || "";
      if (activeTag === "INPUT" || activeTag === "TEXTAREA") return;

      if (e.key === "ArrowLeft" && state.currentIdx > 0) loadTopicByIndex(state.currentIdx - 1);
      else if (e.key === "ArrowRight" && state.currentIdx < state.flatTopics.length - 1) {
        loadTopicByIndex(state.currentIdx + 1);
      }
    });
  }

  async function init() {
    loadPreferences();
    bindEvents();

    try {
      const res = await fetch("./data/revision_points.json");
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      state.units = data.units || [];

      state.flatTopics = [];
      state.topicMap.clear();
      state.units.forEach((unit) => {
        unit.topics.forEach((t) => {
          const item = {
            ...t,
            unitId: unit.id,
            unitRoman: unit.roman,
            unitTitle: unit.title,
            unitAccent: unit.accent,
          };
          state.topicMap.set(item.id, state.flatTopics.length);
          state.flatTopics.push(item);
        });
      });

      const hashId = window.location.hash.replace(/^#/, "");
      const lastId = localStorage.getItem(KEYS.LAST) || "";
      let startIdx = 0;
      if (state.topicMap.has(hashId)) startIdx = state.topicMap.get(hashId);
      else if (state.topicMap.has(lastId)) startIdx = state.topicMap.get(lastId);

      loadTopicByIndex(startIdx, true);
    } catch (err) {
      elReader.innerHTML = `<div style="padding:24px;color:var(--text-secondary);">Failed to load revision points: ${escapeHtml(String(err))}</div>`;
    }
  }

  init();
})();
