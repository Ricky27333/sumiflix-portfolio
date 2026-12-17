/**
 * Pure Red & Black Netflix-style SVG poster artwork for SUMIFLIX.
 */
(function () {
  function netflixCornerMark() {
    return `<text x="294" y="34" text-anchor="end" fill="#e50914" font-family="Bebas Neue,Impact,sans-serif" font-size="28" letter-spacing="1">N</text>`;
  }

  function projectPosterSvg(proj) {
    if (proj.slug === "aiot-vertical-farming") {
      return `
        <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="bgAgri" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stop-color="#220305"/>
              <stop offset="100%" stop-color="#050505"/>
            </linearGradient>
          </defs>
          <rect width="320" height="180" fill="url(#bgAgri)"/>
          <circle cx="245" cy="44" r="76" fill="#e50914" opacity="0.16"/>
          <rect x="152" y="24" width="12" height="128" rx="3" fill="#404040"/>
          <rect x="124" y="42" width="68" height="15" rx="4" fill="#e50914"/>
          <rect x="118" y="74" width="80" height="15" rx="4" fill="#b20710"/>
          <rect x="124" y="106" width="68" height="15" rx="4" fill="#e50914" opacity="0.82"/>
          <circle cx="82" cy="58" r="4" fill="#ffffff"/>
          <circle cx="82" cy="90" r="4" fill="#e50914"/>
          <path d="M86 58 L124 49 M86 90 L118 81" stroke="#a3a3a3" stroke-width="1.6" stroke-dasharray="4 3"/>
          ${netflixCornerMark()}
          <text x="16" y="162" fill="#ffffff" font-family="Inter,sans-serif" font-weight="800" font-size="13">AGRINEX • AIOT VERTICAL FARMING</text>
        </svg>`;
    }
    if (proj.slug === "indoor-air-quality-monitoring") {
      return `
        <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
          <defs>
            <linearGradient id="bgAir" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stop-color="#190406"/>
              <stop offset="100%" stop-color="#050505"/>
            </linearGradient>
          </defs>
          <rect width="320" height="180" fill="url(#bgAir)"/>
          <circle cx="230" cy="74" r="64" fill="#e50914" opacity="0.14"/>
          <path d="M24 102 Q88 64 152 96 T292 74" fill="none" stroke="#e50914" stroke-width="3.5"/>
          <path d="M24 122 Q98 94 166 116 T296 98" fill="none" stroke="#ffffff" stroke-width="1.8" opacity="0.5"/>
          <rect x="196" y="38" width="84" height="44" rx="5" fill="#0d0d0d" stroke="#e50914" stroke-width="1.8"/>
          <text x="238" y="65" text-anchor="middle" fill="#ffffff" font-family="Inter,sans-serif" font-weight="800" font-size="15">AQI LIVE</text>
          ${netflixCornerMark()}
          <text x="16" y="162" fill="#ffffff" font-family="Inter,sans-serif" font-weight="800" font-size="13">INDOOR AIR QUALITY MONITOR</text>
        </svg>`;
    }
    if (proj.slug === "arduino-radar-detection") {
      return `
        <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
          <rect width="320" height="180" fill="#080808"/>
          <g transform="translate(160,136)">
            <path d="M-110 0 A110 110 0 0 1 110 0" fill="none" stroke="#e50914" stroke-width="1.8" opacity="0.4"/>
            <path d="M-75 0 A75 75 0 0 1 75 0" fill="none" stroke="#e50914" stroke-width="1.8" opacity="0.55"/>
            <path d="M-40 0 A40 40 0 0 1 40 0" fill="none" stroke="#e50914" stroke-width="1.8" opacity="0.75"/>
            <line x1="0" y1="0" x2="68" y2="-72" stroke="#ff1f2c" stroke-width="3"/>
            <circle cx="54" cy="-58" r="5.5" fill="#ffffff"/>
          </g>
          ${netflixCornerMark()}
          <text x="16" y="162" fill="#ffffff" font-family="Inter,sans-serif" font-weight="800" font-size="13">ARDUINO RADAR DETECTION</text>
        </svg>`;
    }
    return `
      <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="bgCafe" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#280508"/>
            <stop offset="100%" stop-color="#050505"/>
          </linearGradient>
        </defs>
        <rect width="320" height="180" fill="url(#bgCafe)"/>
        <rect x="114" y="54" width="76" height="58" rx="8" fill="#141414" stroke="#e50914" stroke-width="2.2"/>
        <path d="M190 68 C208 68 208 96 190 96" fill="none" stroke="#e50914" stroke-width="4"/>
        <path d="M136 42 Q141 28 136 20 M156 42 Q161 28 156 20" fill="none" stroke="#ffffff" stroke-width="2.2" opacity="0.75"/>
        ${netflixCornerMark()}
        <text x="16" y="162" fill="#ffffff" font-family="Inter,sans-serif" font-weight="800" font-size="13">FREELANCE CAFE WEBSITE</text>
      </svg>`;
  }

  function skillPosterSvg(skill, idx) {
    const shade = idx % 2 === 0 ? "#1a0406" : "#111111";
    return `
      <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
        <rect width="320" height="180" fill="${shade}"/>
        <circle cx="270" cy="36" r="82" fill="#e50914" opacity="0.18"/>
        <rect x="16" y="22" width="124" height="22" rx="3" fill="#e50914"/>
        <text x="24" y="37" fill="#ffffff" font-family="Inter,sans-serif" font-weight="800" font-size="10">${skill.category.toUpperCase()}</text>
        ${netflixCornerMark()}
        <text x="18" y="96" fill="#ffffff" font-family="Bebas Neue,Impact,sans-serif" font-size="34" letter-spacing="1">${skill.name.slice(0, 20)}</text>
        <text x="18" y="124" fill="#b3b3b3" font-family="Inter,sans-serif" font-size="13">${skill.tagline}</text>
      </svg>`;
  }

  function experiencePosterSvg(exp) {
    const topColor = exp.kind === "Experience" ? "#330408" : exp.kind === "Education" ? "#1c080a" : "#141414";
    return `
      <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <linearGradient id="expG${exp.id}" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="${topColor}"/>
            <stop offset="100%" stop-color="#050505"/>
          </linearGradient>
        </defs>
        <rect width="320" height="180" fill="url(#expG${exp.id})"/>
        <rect x="18" y="22" width="106" height="22" rx="3" fill="#e50914"/>
        <text x="26" y="37" fill="#ffffff" font-family="Inter,sans-serif" font-weight="800" font-size="10">${exp.kind.toUpperCase()}</text>
        ${netflixCornerMark()}
        <text x="18" y="88" fill="#ffffff" font-family="Inter,sans-serif" font-weight="800" font-size="17">${exp.organization.slice(0, 28)}</text>
        <text x="18" y="114" fill="#d4d4d4" font-family="Inter,sans-serif" font-size="13">${exp.period}</text>
        <text x="18" y="152" fill="#999999" font-family="Inter,sans-serif" font-size="12">${exp.location}</text>
      </svg>`;
  }

  function awardPosterSvg(award) {
    return `
      <svg viewBox="0 0 320 180" xmlns="http://www.w3.org/2000/svg">
        <rect width="320" height="180" fill="#0b0b0b"/>
        <circle cx="255" cy="54" r="76" fill="#e50914" opacity="0.2"/>
        ${netflixCornerMark()}
        <text x="20" y="56" fill="#e50914" font-family="Bebas Neue,Impact,sans-serif" font-size="40" letter-spacing="1.5">${award.rank_label}</text>
        <text x="20" y="96" fill="#ffffff" font-family="Inter,sans-serif" font-weight="700" font-size="16">${award.event_name.slice(0, 32)}</text>
        <text x="20" y="150" fill="#a6a6a6" font-family="Inter,sans-serif" font-size="11">SUMIFLIX VERIFIED AWARD</text>
      </svg>`;
  }

  window.sumiflixPosters = {
    projectPosterSvg,
    skillPosterSvg,
    experiencePosterSvg,
    awardPosterSvg,
  };
})();
