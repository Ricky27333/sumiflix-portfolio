/**
 * SUMIFLIX — Full Red & Black Netflix-themed Portfolio Engine
 * Backed by Python FastAPI + SQLite (/api/catalog, /api/watchlist, /api/projects/{slug}/like, /api/messages).
 */
(function () {
  const profileGate = document.getElementById("profileGate");
  const appShell = document.getElementById("appShell");
  const navbar = document.getElementById("navbar");
  const viewerLabel = document.getElementById("viewerLabel");
  const heroViewerGreeting = document.getElementById("heroViewerGreeting");
  const myListBadge = document.getElementById("myListBadge");
  const searchBox = document.getElementById("searchBox");
  const searchInput = document.getElementById("searchInput");
  const searchResultsSection = document.getElementById("searchResultsSection");
  const searchGrid = document.getElementById("searchGrid");
  const detailModalOverlay = document.getElementById("detailModalOverlay");
  const detailModalBody = document.getElementById("detailModalBody");

  let sessionId = localStorage.getItem("sumiflix_session_id");
  if (!sessionId) {
    sessionId = "viewer_" + Math.random().toString(36).slice(2, 10);
    localStorage.setItem("sumiflix_session_id", sessionId);
  }

  let catalog = null;
  let watchlist = [];
  let activeSkillCat = "All";
  let activeExpKind = "All";
  let radarAnimFrame = null;

  function escapeHtml(text) {
    const d = document.createElement("div");
    d.textContent = text ?? "";
    return d.innerHTML;
  }

  function setViewerProfile(role) {
    sessionStorage.setItem("sumiflix_profile", role);
    viewerLabel.textContent = role;
    heroViewerGreeting.innerHTML = `<span>FOR ${escapeHtml(role.toUpperCase())}S</span>`;
    const roleSelect = document.getElementById("roleContext");
    if (roleSelect && [...roleSelect.options].some((o) => o.value === role)) {
      roleSelect.value = role;
    }
    profileGate.classList.add("hidden");
    appShell.classList.remove("hidden");
  }

  function renderAllRows() {
    if (!catalog) return;
    renderProjectsRow();
    renderSkillPills();
    renderSkillsRow();
    renderExperienceRow();
    renderAwardsRow();
    renderMyListRow();
    updateHeroWatchlistBtn();
  }

  function updateHeroWatchlistBtn() {
    const btn = document.getElementById("heroListBtn");
    const saved = watchlist.includes("project:aiot-vertical-farming");
    btn.textContent = saved ? "✓ In My List" : "+ My List";
  }

  async function toggleWatchlist(itemKey) {
    try {
      const res = await fetch("/api/watchlist/toggle", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ session_id: sessionId, item_key: itemKey }),
      });
      if (res.ok) {
        const data = await res.json();
        watchlist = data.items;
        myListBadge.textContent = String(watchlist.length);
        renderAllRows();
      }
    } catch (_err) {}
  }

  async function likeProject(slug) {
    try {
      const res = await fetch(`/api/projects/${encodeURIComponent(slug)}/like`, {
        method: "POST",
      });
      if (res.ok) {
        const updated = await res.json();
        const target = catalog.projects.find((p) => p.slug === slug);
        if (target) target.likes_count = updated.likes_count;
        renderProjectsRow();
        return updated.likes_count;
      }
    } catch (_err) {}
    return null;
  }

  function createProjectCard(proj) {
    const key = `project:${proj.slug}`;
    const inList = watchlist.includes(key);
    const card = document.createElement("article");
    card.className = "nf-card";
    card.innerHTML = `
      <div class="card-poster">
        ${window.sumiflixPosters.projectPosterSvg(proj)}
        <span class="card-badge-top">${escapeHtml(proj.badge)}</span>
      </div>
      <div class="card-body">
        <div class="card-title">${escapeHtml(proj.title)}</div>
        <div class="card-meta">
          <span class="match-text">${escapeHtml(proj.category)}</span>
          <span>${escapeHtml(proj.period)}</span>
        </div>
        <p class="card-desc">${escapeHtml(proj.summary)}</p>
        <div class="card-actions-mini">
          <div style="display:flex; gap:6px;">
            <button class="circle-btn" data-action="open" title="Inspect details">▶</button>
            <button class="circle-btn ${inList ? "active" : ""}" data-action="list" title="Toggle My List">${inList ? "✓" : "+"}</button>
            <button class="circle-btn" data-action="like" title="Endorse project">♥ ${proj.likes_count}</button>
          </div>
          <span style="font-size:11px; color:#a6a6a6;">${proj.live_url ? "Live App" : "Specs"}</span>
        </div>
      </div>
    `;

    card.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-action]");
      if (btn) {
        e.stopPropagation();
        const act = btn.dataset.action;
        if (act === "list") toggleWatchlist(key);
        else if (act === "like") likeProject(proj.slug);
        else openProjectModal(proj);
        return;
      }
      openProjectModal(proj);
    });

    return card;
  }

  function renderProjectsRow() {
    const track = document.getElementById("projectsTrack");
    track.innerHTML = "";
    catalog.projects.forEach((proj, idx) => {
      const wrap = document.createElement("div");
      wrap.className = "top10-item";
      const num = document.createElement("span");
      num.className = "top10-rank";
      num.textContent = String(idx + 1);
      wrap.appendChild(num);
      wrap.appendChild(createProjectCard(proj));
      track.appendChild(wrap);
    });
  }

  function renderSkillPills() {
    const pillsWrap = document.getElementById("skillFilterPills");
    const cats = ["All", ...new Set(catalog.skills.map((s) => s.category))];
    pillsWrap.innerHTML = cats
      .map(
        (c) =>
          `<button class="pill ${c === activeSkillCat ? "active" : ""}" data-skill-cat="${escapeHtml(c)}">${escapeHtml(c)}</button>`
      )
      .join("");
    pillsWrap.querySelectorAll("[data-skill-cat]").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeSkillCat = btn.dataset.skillCat;
        renderSkillPills();
        renderSkillsRow();
      });
    });
  }

  function renderSkillsRow() {
    const track = document.getElementById("skillsTrack");
    track.innerHTML = "";
    const filtered =
      activeSkillCat === "All"
        ? catalog.skills
        : catalog.skills.filter((s) => s.category === activeSkillCat);

    filtered.forEach((skill, idx) => {
      const key = `skill:${skill.id}`;
      const inList = watchlist.includes(key);
      const card = document.createElement("article");
      card.className = "nf-card";
      card.innerHTML = `
        <div class="card-poster">
          ${window.sumiflixPosters.skillPosterSvg(skill, idx)}
          ${skill.verified_on ? `<span class="card-badge-top">✓ ${escapeHtml(skill.verified_on)}</span>` : ""}
        </div>
        <div class="card-body">
          <div class="card-title">${escapeHtml(skill.name)}</div>
          <div class="card-meta">
            <span class="match-text">${escapeHtml(skill.category)}</span>
            <span>${skill.level}%</span>
          </div>
          <div class="skill-meter"><div class="skill-meter-fill" style="width:${skill.level}%"></div></div>
          <p class="card-desc" style="margin-top:4px;">${escapeHtml(skill.description)}</p>
          <div class="card-actions-mini">
            <button class="circle-btn ${inList ? "active" : ""}" data-list-key="${key}" title="Toggle My List">${inList ? "✓" : "+"}</button>
            <span style="font-size:11px; color:#a6a6a6;">View skill</span>
          </div>
        </div>
      `;
      card.addEventListener("click", (e) => {
        const listBtn = e.target.closest("[data-list-key]");
        if (listBtn) {
          e.stopPropagation();
          toggleWatchlist(key);
          return;
        }
        openSkillModal(skill);
      });
      track.appendChild(card);
    });
  }

  function renderExperienceRow() {
    const track = document.getElementById("experienceTrack");
    track.innerHTML = "";
    const filtered =
      activeExpKind === "All"
        ? catalog.experiences
        : catalog.experiences.filter((e) => e.kind === activeExpKind);

    filtered.forEach((exp) => {
      const card = document.createElement("article");
      card.className = "nf-card";
      card.innerHTML = `
        <div class="card-poster">
          ${window.sumiflixPosters.experiencePosterSvg(exp)}
          <span class="card-badge-top">${escapeHtml(exp.badge)}</span>
        </div>
        <div class="card-body">
          <div class="card-title">${escapeHtml(exp.title)}</div>
          <div class="card-meta">
            <span class="match-text">${escapeHtml(exp.kind)}</span>
            <span>${escapeHtml(exp.period)}</span>
          </div>
          <p class="card-desc">${escapeHtml(exp.description)}</p>
        </div>
      `;
      card.addEventListener("click", () => openExperienceModal(exp));
      track.appendChild(card);
    });
  }

  function renderAwardsRow() {
    const track = document.getElementById("awardsTrack");
    track.innerHTML = "";
    catalog.awards.forEach((aw) => {
      const key = `award:${aw.id}`;
      const inList = watchlist.includes(key);
      const card = document.createElement("article");
      card.className = "nf-card";
      card.innerHTML = `
        <div class="card-poster">
          ${window.sumiflixPosters.awardPosterSvg(aw)}
          <span class="card-badge-top">${escapeHtml(aw.rank_label)}</span>
        </div>
        <div class="card-body">
          <div class="card-title">${escapeHtml(aw.title)}</div>
          <div class="card-meta">
            <span class="match-text">${escapeHtml(aw.year_label)}</span>
            <span>${escapeHtml(aw.event_name)}</span>
          </div>
          <div class="card-actions-mini">
            <button class="circle-btn ${inList ? "active" : ""}" data-list-key="${key}" title="Toggle My List">${inList ? "✓" : "+"}</button>
            <span style="font-size:11px; color:#a6a6a6;">Award Winner</span>
          </div>
        </div>
      `;
      card.addEventListener("click", (e) => {
        const listBtn = e.target.closest("[data-list-key]");
        if (listBtn) {
          e.stopPropagation();
          toggleWatchlist(key);
        }
      });
      track.appendChild(card);
    });
  }

  function renderMyListRow() {
    const track = document.getElementById("myListTrack");
    myListBadge.textContent = String(watchlist.length);
    track.innerHTML = "";

    if (!watchlist.length) {
      track.innerHTML = `<div class="empty-mylist">Your list is empty. Click <strong>+ My List</strong> on any project, skill, or award to bookmark it in SQLite.</div>`;
      return;
    }

    watchlist.forEach((key) => {
      if (key.startsWith("project:")) {
        const slug = key.slice("project:".length);
        const proj = catalog.projects.find((p) => p.slug === slug);
        if (proj) track.appendChild(createProjectCard(proj));
      } else if (key.startsWith("skill:")) {
        const id = Number(key.slice("skill:".length));
        const skill = catalog.skills.find((s) => s.id === id);
        if (skill) {
          const card = document.createElement("article");
          card.className = "nf-card";
          card.innerHTML = `
            <div class="card-poster">${window.sumiflixPosters.skillPosterSvg(skill, id)}</div>
            <div class="card-body">
              <div class="card-title">${escapeHtml(skill.name)}</div>
              <div class="card-meta"><span class="match-text">${escapeHtml(skill.category)}</span><span>${skill.level}%</span></div>
              <div class="card-actions-mini">
                <button class="circle-btn active" title="Remove from My List">✓</button>
                <span style="font-size:11px; color:#a6a6a6;">Saved Skill</span>
              </div>
            </div>`;
          card.querySelector(".circle-btn").addEventListener("click", (e) => {
            e.stopPropagation();
            toggleWatchlist(key);
          });
          card.addEventListener("click", () => openSkillModal(skill));
          track.appendChild(card);
        }
      } else if (key.startsWith("award:")) {
        const id = Number(key.slice("award:".length));
        const aw = catalog.awards.find((a) => a.id === id);
        if (aw) {
          const card = document.createElement("article");
          card.className = "nf-card";
          card.innerHTML = `
            <div class="card-poster">${window.sumiflixPosters.awardPosterSvg(aw)}</div>
            <div class="card-body">
              <div class="card-title">${escapeHtml(aw.title)}</div>
              <div class="card-meta"><span class="match-text">${escapeHtml(aw.rank_label)}</span></div>
              <div class="card-actions-mini">
                <button class="circle-btn active" title="Remove from My List">✓</button>
                <span style="font-size:11px; color:#a6a6a6;">Saved Award</span>
              </div>
            </div>`;
          card.querySelector(".circle-btn").addEventListener("click", (e) => {
            e.stopPropagation();
            toggleWatchlist(key);
          });
          track.appendChild(card);
        }
      }
    });
  }

  function closeModal() {
    if (radarAnimFrame) {
      cancelAnimationFrame(radarAnimFrame);
      radarAnimFrame = null;
    }
    detailModalOverlay.classList.add("hidden");
  }

  function openProjectModal(proj) {
    const key = `project:${proj.slug}`;
    const inList = watchlist.includes(key);
    detailModalOverlay.classList.remove("hidden");

    detailModalBody.innerHTML = `
      <div class="modal-hero">
        <div class="n-series-tag"><span class="n-mark">N</span><span>${escapeHtml(proj.duration_label.toUpperCase())}</span></div>
        <h2 class="hero-title" style="font-size:44px;">${escapeHtml(proj.title)}</h2>
        <div class="hero-meta-row">
          <span class="match-text">${escapeHtml(proj.category)}</span>
          <span class="dot-sep">•</span>
          <span>${escapeHtml(proj.period)}</span>
          <span class="dot-sep">•</span>
          <span class="maturity-box">${escapeHtml(proj.badge)}</span>
        </div>
        <div class="hero-cta-row">
          ${
            proj.live_url
              ? `<a href="${escapeHtml(proj.live_url)}" target="_blank" rel="noopener" class="nf-btn play">▶ Open Live App ↗</a>`
              : ""
          }
          <button class="nf-btn secondary" id="modalToggleListBtn">${inList ? "✓ In My List" : "+ My List"}</button>
          <button class="nf-btn secondary" id="modalLikeBtn">♥ Endorse (<span id="modalLikeCount">${proj.likes_count}</span>)</button>
        </div>
      </div>

      <div class="modal-inner">
        <p style="font-size:16px; color:#e5e5e5;">${escapeHtml(proj.summary)}</p>
        <div class="tech-badges">
          ${proj.tech_stack.map((t) => `<span class="tech-badge">${escapeHtml(t)}</span>`).join("")}
        </div>
        <div class="episode-list">
          ${proj.highlights
            .map(
              (h, idx) => `
            <div class="episode-item">
              <div class="ep-num">${idx + 1}</div>
              <div>${escapeHtml(h)}</div>
            </div>`
            )
            .join("")}
        </div>
        <div id="projectInteractiveMount"></div>
      </div>
    `;

    document.getElementById("modalToggleListBtn").addEventListener("click", async (e) => {
      await toggleWatchlist(key);
      const nowSaved = watchlist.includes(key);
      e.currentTarget.textContent = nowSaved ? "✓ In My List" : "+ My List";
    });

    document.getElementById("modalLikeBtn").addEventListener("click", async () => {
      const updatedCount = await likeProject(proj.slug);
      if (updatedCount !== null) {
        document.getElementById("modalLikeCount").textContent = String(updatedCount);
      }
    });

    mountProjectSimulator(proj, document.getElementById("projectInteractiveMount"));
  }

  function mountProjectSimulator(proj, mountEl) {
    if (!mountEl) return;
    if (proj.slug === "aiot-vertical-farming") {
      let tier = "Top Pole";
      let autoPump = true;
      mountEl.innerHTML = `
        <div class="sim-box">
          <strong>Vertical Pole Telemetry Concept Preview</strong>
          <div class="sim-controls">
            <button class="pill active" data-tier="Top Pole">Top Pole</button>
            <button class="pill" data-tier="Mid Pole">Mid Pole</button>
            <button class="pill" data-tier="Bottom Pole">Bottom Pole</button>
            <button class="nf-btn small red" id="simPumpBtn">Auto-Irrigation: ON</button>
          </div>
          <div class="sim-readout">
            <div class="sim-metric"><div class="k">Soil Tier</div><div class="v" id="simTierVal">Top Pole</div></div>
            <div class="sim-metric"><div class="k">Simulated Moisture</div><div class="v" id="simMoistVal">72%</div></div>
            <div class="sim-metric"><div class="k">Crop Status</div><div class="v" id="simHealthVal">Optimal</div></div>
          </div>
        </div>`;
      const refresh = () => {
        const base = tier === "Top Pole" ? 72 : tier === "Mid Pole" ? 66 : 61;
        const moist = autoPump ? base : base - 18;
        document.getElementById("simTierVal").textContent = tier;
        document.getElementById("simMoistVal").textContent = `${moist}%`;
        const hEl = document.getElementById("simHealthVal");
        hEl.textContent = moist >= 55 ? "Optimal" : "Irrigation Needed";
        hEl.style.color = moist >= 55 ? "#ffffff" : "#ff1f2c";
      };
      mountEl.querySelectorAll("[data-tier]").forEach((btn) => {
        btn.addEventListener("click", () => {
          tier = btn.dataset.tier;
          mountEl.querySelectorAll("[data-tier]").forEach((b) => b.classList.remove("active"));
          btn.classList.add("active");
          refresh();
        });
      });
      document.getElementById("simPumpBtn").addEventListener("click", (e) => {
        autoPump = !autoPump;
        e.currentTarget.textContent = `Auto-Irrigation: ${autoPump ? "ON" : "OFF"}`;
        refresh();
      });
    } else if (proj.slug === "arduino-radar-detection") {
      mountEl.innerHTML = `
        <div class="sim-box">
          <strong>Arduino Radar Sweep Preview — Move cursor over scope to place target</strong>
          <canvas id="radarSimCanvas" width="460" height="190" style="width:100%; max-width:460px; background:#050505; border-radius:4px; border:1px solid #e50914;"></canvas>
          <div class="sim-readout">
            <div class="sim-metric"><div class="k">Servo Angle</div><div class="v" id="radAngle">45°</div></div>
            <div class="sim-metric"><div class="k">Target Distance</div><div class="v" id="radDist">34 cm</div></div>
          </div>
        </div>`;
      const rCanvas = document.getElementById("radarSimCanvas");
      const rCtx = rCanvas.getContext("2d");
      let target = { x: 310, y: 80 };
      let sweep = 0;

      rCanvas.addEventListener("mousemove", (e) => {
        const rect = rCanvas.getBoundingClientRect();
        target.x = ((e.clientX - rect.left) / rect.width) * rCanvas.width;
        target.y = ((e.clientY - rect.top) / rect.height) * rCanvas.height;
      });

      function drawRadar() {
        sweep = (sweep + 0.03) % Math.PI;
        const cx = rCanvas.width / 2;
        const cy = rCanvas.height - 16;
        rCtx.fillStyle = "rgba(5, 5, 5, 0.28)";
        rCtx.fillRect(0, 0, rCanvas.width, rCanvas.height);

        rCtx.strokeStyle = "rgba(229, 9, 20, 0.4)";
        [55, 105, 155].forEach((rad) => {
          rCtx.beginPath();
          rCtx.arc(cx, cy, rad, Math.PI, Math.PI * 2);
          rCtx.stroke();
        });

        const sx = cx + Math.cos(Math.PI + sweep) * 165;
        const sy = cy + Math.sin(Math.PI + sweep) * 165;
        rCtx.strokeStyle = "#e50914";
        rCtx.lineWidth = 2.2;
        rCtx.beginPath();
        rCtx.moveTo(cx, cy);
        rCtx.lineTo(sx, sy);
        rCtx.stroke();

        rCtx.fillStyle = "#ffffff";
        rCtx.beginPath();
        rCtx.arc(target.x, target.y, 5, 0, Math.PI * 2);
        rCtx.fill();

        const dx = target.x - cx;
        const dy = Math.max(4, cy - target.y);
        const angleDeg = Math.round((Math.atan2(dy, dx) * 180) / Math.PI);
        const distCm = Math.min(100, Math.max(4, Math.round(Math.hypot(dx, dy) / 2)));
        const angleEl = document.getElementById("radAngle");
        const distEl = document.getElementById("radDist");
        if (angleEl && distEl) {
          angleEl.textContent = `${angleDeg}°`;
          distEl.textContent = `${distCm} cm`;
        }
        radarAnimFrame = requestAnimationFrame(drawRadar);
      }
      radarAnimFrame = requestAnimationFrame(drawRadar);
    } else if (proj.slug === "indoor-air-quality-monitoring") {
      mountEl.innerHTML = `
        <div class="sim-box">
          <strong>Indoor Air Quality Threshold Preview</strong>
          <div class="sim-controls">
            <button class="pill active" data-aqi="38">Normal (38)</button>
            <button class="pill" data-aqi="95">Elevated (95)</button>
            <button class="pill" data-aqi="175">Alert (175)</button>
          </div>
          <div class="sim-readout">
            <div class="sim-metric"><div class="k">Air Quality Index</div><div class="v" id="aqiVal">38</div></div>
            <div class="sim-metric"><div class="k">Threshold State</div><div class="v" id="aqiState">NORMAL</div></div>
          </div>
        </div>`;
      mountEl.querySelectorAll("[data-aqi]").forEach((btn) => {
        btn.addEventListener("click", () => {
          mountEl.querySelectorAll("[data-aqi]").forEach((b) => b.classList.remove("active"));
          btn.classList.add("active");
          const v = Number(btn.dataset.aqi);
          document.getElementById("aqiVal").textContent = String(v);
          const st = document.getElementById("aqiState");
          if (v < 60) {
            st.textContent = "NORMAL";
            st.style.color = "#ffffff";
          } else if (v < 130) {
            st.textContent = "ELEVATED";
            st.style.color = "#d4d4d4";
          } else {
            st.textContent = "ALERT • VENTILATE";
            st.style.color = "#ff1f2c";
          }
        });
      });
    }
  }

  function openSkillModal(skill) {
    detailModalOverlay.classList.remove("hidden");
    detailModalBody.innerHTML = `
      <div class="modal-hero">
        <div class="n-series-tag"><span class="n-mark">N</span><span>SKILL • ${escapeHtml(skill.category.toUpperCase())}</span></div>
        <h2 class="hero-title" style="font-size:44px;">${escapeHtml(skill.name)}</h2>
        <div class="hero-meta-row">
          <span class="match-text">${skill.level}% Focus</span>
          ${skill.verified_on ? `<span class="maturity-box">✓ ${escapeHtml(skill.verified_on)}</span>` : ""}
        </div>
      </div>
      <div class="modal-inner">
        <p style="font-size:16px;">${escapeHtml(skill.description)}</p>
        <div class="skill-meter" style="height:8px;"><div class="skill-meter-fill" style="width:${skill.level}%"></div></div>
      </div>`;
  }

  function openExperienceModal(exp) {
    detailModalOverlay.classList.remove("hidden");
    detailModalBody.innerHTML = `
      <div class="modal-hero">
        <div class="n-series-tag"><span class="n-mark">N</span><span>${escapeHtml(exp.kind.toUpperCase())}</span></div>
        <h2 class="hero-title" style="font-size:40px;">${escapeHtml(exp.title)}</h2>
        <div class="hero-meta-row">
          <span class="match-text">${escapeHtml(exp.organization)}</span>
          <span class="dot-sep">•</span>
          <span>${escapeHtml(exp.period)}</span>
          <span class="dot-sep">•</span>
          <span class="maturity-box">${escapeHtml(exp.badge)}</span>
          <span class="dot-sep">•</span>
          <span>${escapeHtml(exp.location)}</span>
        </div>
      </div>
      <div class="modal-inner">
        <p style="font-size:16px;">${escapeHtml(exp.description)}</p>
        <div class="episode-list">
          ${exp.highlights
            .map((h, i) => `<div class="episode-item"><div class="ep-num">${i + 1}</div><div>${escapeHtml(h)}</div></div>`)
            .join("")}
        </div>
      </div>`;
  }

  function openResumeModal() {
    if (!catalog) return;
    const p = catalog.profile;
    detailModalOverlay.classList.remove("hidden");
    detailModalBody.innerHTML = `
      <div class="modal-hero">
        <div class="cast-spotlight" style="margin-bottom:12px;">
          <img src="/static/images/konduri-hero.jpg" alt="${escapeHtml(p.name)}" class="cast-photo" />
          <div>
            <div class="n-series-tag" style="margin-bottom:4px;"><span class="n-mark">N</span><span>RESUME DOSSIER</span></div>
            <h2 class="hero-title" style="font-size:40px; margin-bottom:2px;">${escapeHtml(p.name)}</h2>
          </div>
        </div>
        <div class="hero-meta-row">
          <span class="match-text">${escapeHtml(p.bytexl_rank)} • Score ${p.bytexl_score}</span>
          <span class="dot-sep">•</span>
          <span>${escapeHtml(p.email)}</span>
          <span class="dot-sep">•</span>
          <span>${escapeHtml(p.phone)}</span>
        </div>
        <div class="hero-cta-row">
          <a href="${escapeHtml(p.github_url)}" target="_blank" rel="noopener" class="nf-btn red small">GitHub ↗</a>
          <a href="${escapeHtml(p.linkedin_url)}" target="_blank" rel="noopener" class="nf-btn secondary small">LinkedIn ↗</a>
          <a href="${escapeHtml(p.bytexl_url)}" target="_blank" rel="noopener" class="nf-btn secondary small">byteXL ↗</a>
        </div>
      </div>
      <div class="modal-inner">
        <p style="color:#e5e5e5;">${escapeHtml(p.summary)}</p>
        <h3>Projects</h3>
        <div class="episode-list">
          ${catalog.projects
            .map(
              (pr, idx) => `
            <div class="episode-item">
              <div class="ep-num">${idx + 1}</div>
              <div>
                <strong>${escapeHtml(pr.title)}</strong> (${escapeHtml(pr.period)})
                ${pr.live_url ? `— <a style="color:#ff1f2c" href="${escapeHtml(pr.live_url)}" target="_blank" rel="noopener">${escapeHtml(pr.live_url)}</a>` : ""}
                <div style="color:#b3b3b3; font-size:14px;">${escapeHtml(pr.summary)}</div>
              </div>
            </div>`
            )
            .join("")}
        </div>
        <h3>Experience, Education &amp; Certifications</h3>
        <div class="episode-list">
          ${catalog.experiences
            .map(
              (ex, idx) => `
            <div class="episode-item">
              <div class="ep-num">${idx + 1}</div>
              <div><strong>${escapeHtml(ex.title)}</strong> — ${escapeHtml(ex.organization)} (${escapeHtml(ex.period)})</div>
            </div>`
            )
            .join("")}
        </div>
        <h3>Achievements</h3>
        <div class="tech-badges">
          ${catalog.awards.map((a) => `<span class="tech-badge">${escapeHtml(a.title)} — ${escapeHtml(a.event_name)}</span>`).join("")}
        </div>
      </div>`;
  }

  function runSearch(query) {
    const q = query.trim().toLowerCase();
    if (!q || !catalog) {
      searchResultsSection.classList.add("hidden");
      return;
    }

    searchResultsSection.classList.remove("hidden");
    searchGrid.innerHTML = "";

    const matches = [];
    catalog.projects.forEach((p) => {
      if ((p.title + p.summary + p.tech_stack.join(" ")).toLowerCase().includes(q)) {
        matches.push(createProjectCard(p));
      }
    });

    catalog.skills.forEach((s, idx) => {
      if ((s.name + s.category + s.description).toLowerCase().includes(q)) {
        const card = document.createElement("article");
        card.className = "nf-card";
        card.innerHTML = `
          <div class="card-poster">${window.sumiflixPosters.skillPosterSvg(s, idx)}</div>
          <div class="card-body">
            <div class="card-title">${escapeHtml(s.name)}</div>
            <div class="card-meta"><span class="match-text">${escapeHtml(s.category)}</span><span>${s.level}%</span></div>
            <p class="card-desc">${escapeHtml(s.description)}</p>
          </div>`;
        card.addEventListener("click", () => openSkillModal(s));
        matches.push(card);
      }
    });

    catalog.experiences.forEach((ex) => {
      if ((ex.title + ex.organization + ex.description).toLowerCase().includes(q)) {
        const card = document.createElement("article");
        card.className = "nf-card";
        card.innerHTML = `
          <div class="card-poster">${window.sumiflixPosters.experiencePosterSvg(ex)}</div>
          <div class="card-body">
            <div class="card-title">${escapeHtml(ex.title)}</div>
            <div class="card-meta"><span class="match-text">${escapeHtml(ex.kind)}</span><span>${escapeHtml(ex.period)}</span></div>
          </div>`;
        card.addEventListener("click", () => openExperienceModal(ex));
        matches.push(card);
      }
    });

    document.getElementById("searchResultsTitle").textContent = `Results for "${query}" (${matches.length})`;
    if (!matches.length) {
      searchGrid.innerHTML = `<div class="empty-mylist">No matching titles found for "${escapeHtml(query)}". Try "Python", "AgriNeX", "Arduino", or "QIS".</div>`;
    } else {
      matches.forEach((el) => searchGrid.appendChild(el));
    }
  }

  async function refreshMessages() {
    const container = document.getElementById("recentMessages");
    try {
      const res = await fetch("/api/messages");
      if (!res.ok) return;
      const items = await res.json();
      if (!items.length) {
        container.innerHTML = `<div class="note-item">No inquiries yet. Send the first message above.</div>`;
        return;
      }
      container.innerHTML = items
        .map(
          (m) => `
        <div class="note-item">
          <strong>${escapeHtml(m.subject)}</strong> • <span style="color:#a6a6a6">${escapeHtml(m.sender_name)} (${escapeHtml(m.role_context)})</span>
          <div style="color:#d4d4d4; margin-top:2px;">${escapeHtml(m.body)}</div>
        </div>`
        )
        .join("");
    } catch (_err) {}
  }

  // Event Hooks
  document.querySelectorAll(".profile-card").forEach((card) => {
    card.addEventListener("click", () => setViewerProfile(card.dataset.profile));
  });

  document.getElementById("gateResumeBtn").addEventListener("click", () => {
    setViewerProfile("Recruiter");
    openResumeModal();
  });

  document.getElementById("switchProfileBtn").addEventListener("click", () => {
    appShell.classList.add("hidden");
    profileGate.classList.remove("hidden");
  });

  document.getElementById("openResumeBtn").addEventListener("click", openResumeModal);
  document.getElementById("detailModalClose").addEventListener("click", closeModal);
  detailModalOverlay.addEventListener("click", (e) => {
    if (e.target === detailModalOverlay) closeModal();
  });
  window.addEventListener("keydown", (e) => {
    if (e.key === "Escape") closeModal();
  });

  window.addEventListener("scroll", () => {
    navbar.classList.toggle("scrolled", window.scrollY > 24);
  });

  document.getElementById("searchToggleBtn").addEventListener("click", () => {
    searchBox.classList.toggle("open");
    if (searchBox.classList.contains("open")) searchInput.focus();
  });

  searchInput.addEventListener("input", () => runSearch(searchInput.value));
  document.getElementById("clearSearchBtn").addEventListener("click", () => {
    searchInput.value = "";
    searchResultsSection.classList.add("hidden");
  });

  document.querySelectorAll(".scroll-arrow").forEach((btn) => {
    btn.addEventListener("click", () => {
      const track = document.getElementById(btn.dataset.scroll);
      if (track) track.scrollBy({ left: Number(btn.dataset.dir) * 580, behavior: "smooth" });
    });
  });

  document.querySelectorAll("[data-exp-kind]").forEach((btn) => {
    btn.addEventListener("click", () => {
      activeExpKind = btn.dataset.expKind;
      document.querySelectorAll("[data-exp-kind]").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      renderExperienceRow();
    });
  });

  document.getElementById("heroInfoBtn").addEventListener("click", () => {
    if (catalog?.projects?.[0]) openProjectModal(catalog.projects[0]);
  });

  document.getElementById("heroListBtn").addEventListener("click", () => {
    toggleWatchlist("project:aiot-vertical-farming");
  });

  document.getElementById("contactForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const feedback = document.getElementById("formFeedback");
    feedback.className = "form-feedback";
    feedback.textContent = "Sending...";

    try {
      const res = await fetch("/api/messages", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          sender_name: document.getElementById("senderName").value,
          sender_email: document.getElementById("senderEmail").value,
          role_context: document.getElementById("roleContext").value,
          subject: document.getElementById("msgSubject").value,
          body: document.getElementById("msgBody").value,
        }),
      });
      if (!res.ok) {
        const err = await res.json();
        throw new Error(err.detail?.[0]?.msg || err.detail || "Could not send message.");
      }
      feedback.className = "form-feedback ok";
      feedback.textContent = "Inquiry saved.";
      e.target.reset();
      await refreshMessages();
    } catch (err) {
      feedback.className = "form-feedback err";
      feedback.textContent = err.message;
    }
  });

  // Boot
  async function init() {
    const savedProfile = sessionStorage.getItem("sumiflix_profile");
    if (savedProfile) setViewerProfile(savedProfile);

    try {
      const [catRes, wlRes] = await Promise.all([
        fetch("/api/catalog"),
        fetch(`/api/watchlist/${encodeURIComponent(sessionId)}`),
      ]);
      if (catRes.ok) {
        catalog = await catRes.json();
        document.getElementById("heroTitle").textContent = catalog.profile.name.toUpperCase();
        document.getElementById("heroSubline").textContent = catalog.profile.headline;
        document.getElementById("contactEmailLink").textContent = catalog.profile.email;
        document.getElementById("contactEmailLink").href = `mailto:${catalog.profile.email}`;
        document.getElementById("contactPhoneText").textContent = catalog.profile.phone;
        document.getElementById("contactByteXlText").textContent = `${catalog.profile.bytexl_score} • ${catalog.profile.bytexl_rank}`;
        document.getElementById("backendHealthText").textContent = "FastAPI + SQLite Online";
      }
      if (wlRes.ok) {
        const wl = await wlRes.json();
        watchlist = wl.items || [];
      }
      renderAllRows();
      await refreshMessages();
    } catch (_err) {
      document.getElementById("backendHealthText").textContent = "Offline Mode";
    }
  }

  init();
})();
