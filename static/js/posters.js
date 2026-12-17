/**
 * Custom crisp SVG poster generators for SUMIFLIX Netflix cards.
 */
(function () {
  function projectPosterSvg(proj) {
    if (proj.slug === "aiot-vertical-farming") {
      return `
        <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="bgAgri" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stop-color="#052e16"/>
              <stop offset="100%" stop-color="#111827"/>
            </linearGradient>
          </defs>
          <rect width="320" height="180" fill="url(#bgAgri)"/>
          <circle cx="245" cy="50" r="65" fill="#22c55e" opacity="0.18"/>
          <rect x="148" y="24" width="14" height="132" rx="4" fill="#64748b"/>
          <rect x="122" y="42" width="66" height="16" rx="6" fill="#22c55e"/>
          <rect x="116" y="76" width="78" height="16" rx="6" fill="#16a34a"/>
          <rect x="122" y="110" width="66" height="16" rx="6" fill="#4ade80"/>
          <circle cx="80" cy="60" r="5" fill="#38bdf8"/>
          <circle cx="80" cy="95" r="5" fill="#4ade80"/>
          <path d="M85 60 L122 50 M85 95 L116 84" stroke="#38bdf8" stroke-width="2" stroke-dasharray="4 3"/>
          <text x="16" y="162" fill="#e5e7eb" font-family="Inter,sans-serif" font-weight="800" font-size="14">AGRINEX • AIOT POLE</text>
        </svg>`;
    }
    if (proj.slug === "indoor-air-quality-monitoring") {
      return `
        <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="bgAir" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stop-color="#082f49"/>
              <stop offset="100%" stop-color="#111827"/>
            </linearGradient>
          </defs>
          <rect width="320" height="180" fill="url(#bgAir)"/>
          <circle cx="220" cy="82" r="52" fill="#38bdf8" opacity="0.16"/>
          <path d="M30 105 Q90 65 150 98 T280 78" fill="none" stroke="#38bdf8" stroke-width="4"/>
          <path d="M30 125 Q100 95 165 118 T290 102" fill="none" stroke="#7dd3fc" stroke-width="2.5" opacity="0.65"/>
          <rect x="200" y="40" width="76" height="44" rx="6" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
          <text x="238" y="67" text-anchor="middle" fill="#4ade80" font-family="Inter,sans-serif" font-weight="800" font-size="16">AQI 42</text>
          <text x="16" y="162" fill="#e5e7eb" font-family="Inter,sans-serif" font-weight="800" font-size="14">INDOOR AIR TELEMETRY</text>
        </svg>`;
    }
    if (proj.slug === "arduino-radar-detection") {
      return `
        <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
          <rect width="320" height="180" fill="#06221b"/>
          <g transform="translate(160,136)">
            <path d="M-110 0 A110 110 0 0 1 110 0" fill="none" stroke="#10b981" stroke-width="2" opacity="0.45"/>
            <path d="M-75 0 A75 75 0 0 1 75 0" fill="none" stroke="#10b981" stroke-width="2" opacity="0.55"/>
            <path d="M-40 0 A40 40 0 0 1 40 0" fill="none" stroke="#10b981" stroke-width="2" opacity="0.7"/>
            <line x1="0" y1="0" x2="68" y2="-72" stroke="#34d399" stroke-width="3"/>
            <circle cx="54" cy="-58" r="6" fill="#ef4444"/>
          </g>
          <text x="16" y="162" fill="#e5e7eb" font-family="Inter,sans-serif" font-weight="800" font-size="14">ARDUINO RADAR SWEEP</text>
        </svg>`;
    }
    return `
      <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="bgCafe" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#4c0519"/>
            <stop offset="100%" stop-color="#18181b"/>
          </linearGradient>
        </defs>
        <rect width="320" height="180" fill="url(#bgCafe)"/>
        <rect x="112" y="54" width="76" height="58" rx="10" fill="#f43f5e" opacity="0.25" stroke="#fda4af" stroke-width="2"/>
        <path d="M188 68 C206 68 206 96 188 96" fill="none" stroke="#fda4af" stroke-width="4"/>
        <path d="M135 42 Q140 28 135 20 M155 42 Q160 28 155 20" fill="none" stroke="#fecdd3" stroke-width="2.5"/>
        <text x="16" y="162" fill="#e5e7eb" font-family="Inter,sans-serif" font-weight="800" font-size="14">FREELANCE CAFE WEB</text>
      </svg>`;
  }

  function skillPosterSvg(skill, idx) {
    const colors = ["#e50914", "#2563eb", "#16a34a", "#9333ea", "#0891b2", "#d97706", "#db2777", "#059669"];
    const accent = colors[idx % colors.length];
    return `
      <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
        <rect width="320" height="180" fill="#18181f"/>
        <circle cx="265" cy="40" r="78" fill="${accent}" opacity="0.22"/>
        <rect x="16" y="22" width="110" height="22" rx="4" fill="${accent}" opacity="0.9"/>
        <text x="24" y="37" fill="#fff" font-family="Inter,sans-serif" font-weight="800" font-size="11">${skill.category.toUpperCase()}</text>
        <text x="18" y="96" fill="#fff" font-family="Bebas Neue,Impact,sans-serif" font-size="34" letter-spacing="1">${skill.name.slice(0, 20)}</text>
        <text x="18" y="124" fill="#d4d4d8" font-family="Inter,sans-serif" font-size="13">${skill.tagline}</text>
      </svg>`;
  }

  function experiencePosterSvg(exp) {
    const palette = {
      Experience: ["#7f1d1d", "#e50914"],
      Education: ["#1e3a8a", "#3b82f6"],
      Certification: ["#14532d", "#22c55e"],
    }[exp.kind] || ["#312e81", "#6366f1"];

    return `
      <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="expG${exp.id}" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="${palette[0]}"/>
            <stop offset="100%" stop-color="#141418"/>
          </linearGradient>
        </defs>
        <rect width="320" height="180" fill="url(#expG${exp.id})"/>
        <rect x="18" y="22" width="96" height="22" rx="4" fill="${palette[1]}"/>
        <text x="26" y="37" fill="#fff" font-family="Inter,sans-serif" font-weight="800" font-size="11">${exp.kind.toUpperCase()}</text>
        <text x="18" y="88" fill="#fff" font-family="Inter,sans-serif" font-weight="800" font-size="18">${exp.organization.slice(0, 28)}</text>
        <text x="18" y="114" fill="#cbd5e1" font-family="Inter,sans-serif" font-size="13">${exp.period}</text>
        <text x="18" y="154" fill="#94a3b8" font-family="Inter,sans-serif" font-size="12">${exp.location}</text>
      </svg>`;
  }

  function awardPosterSvg(award) {
    const isFirst = award.rank_label.includes("1ST");
    const gold = isFirst ? "#f59e0b" : "#38bdf8";
    return `
      <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
        <rect width="320" height="180" fill="#1b1610"/>
        <circle cx="250" cy="60" r="70" fill="${gold}" opacity="0.2"/>
        <text x="20" y="54" fill="${gold}" font-family="Bebas Neue,Impact,sans-serif" font-size="38" letter-spacing="1.5">${award.rank_label}</text>
        <text x="20" y="96" fill="#fff" font-family="Inter,sans-serif" font-weight="700" font-size="16">${award.event_name.slice(0, 32)}</text>
        <text x="20" y="150" fill="#d6d3d1" font-family="Inter,sans-serif" font-size="12">SUMIFLIX AWARD ORIGINAL</text>
      </svg>`;
  }

  window.sumiflixPosters = {
    projectPosterSvg,
    skillPosterSvg,
    experiencePosterSvg,
    awardPosterSvg,
  };
})();
