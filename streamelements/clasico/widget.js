const DEFAULT_BASE_URL = "https://tomasgerling.github.io/cualquiera98-twitch-alerts/assets";

let config = {
  baseUrl: DEFAULT_BASE_URL,
  spriteFormat: "apng",
  volume: 0.65,
  durationMs: 5500,
  channelName: "Cualquiera98",
  followText: "¡{user} se sumó a la selva! Gracias por el follow, genio",
  followSubtext: "Bienvenido al stream de Cualquiera98",
  subText: "¡{user} se suscribió! Qué crack, aguante la banda",
  subSubtext: "Nivel +1 en la selva",
  resubText: "¡{user} renovó la sub por {months} meses! Un fenómeno",
  giftText: "¡{user} regaló {amount} sub(s)! Tremendo capo",
  giftSubtext: "Lluvia de regalos en el chat",
  bitsText: "¡{user} tiró {amount} bits!",
  raidText: "¡Se pudre todo! {user} cae con {amount} raiders",
  raidSubtext: "Abran paso a la manada",
};

const ALERTS_META = {
  follow: { badge: "NUEVO FOLLOWER", accent: "#4ade80", accentDark: "#15803d", durationMs: 4800 },
  sub:    { badge: "NUEVA SUB",      accent: "#facc15", accentDark: "#a16207", durationMs: 6000 },
  resub:  { badge: "RESUB",          accent: "#fb923c", accentDark: "#c2410c", durationMs: 6200 },
  gift:   { badge: "SUB REGALADA",   accent: "#f472b6", accentDark: "#be185d", durationMs: 6200 },
  bits:   { badge: "BITS",           accent: "#38bdf8", accentDark: "#0369a1", durationMs: 6000 },
  raid:   { badge: "¡RAID!",         accent: "#c084fc", accentDark: "#7e22ce", durationMs: 6800 },
};

const stage = document.getElementById("se-alert-stage");
const queue = [];
let isPlaying = false;

function escapeHtml(str) {
  return String(str ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function formatText(tpl, data, highlight = true) {
  const userHtml = highlight
    ? `<span class="highlight">${escapeHtml(data.user)}</span>`
    : escapeHtml(data.user);
  return escapeHtml(tpl)
    .replace(/\{user\}/g, () => userHtml)
    .replace(/\{amount\}/g, () => `<span class="highlight">${escapeHtml(data.amount)}</span>`)
    .replace(/\{months\}/g, () => `<span class="highlight">${escapeHtml(data.months)}</span>`)
    .replace(/\{message\}/g, () => escapeHtml(data.message || ""));
}

function playSound(type) {
  if (config.volume <= 0) return;
  try {
    const audio = new Audio(`${config.baseUrl}/sounds/${type}.mp3`);
    audio.volume = Math.max(0, Math.min(1, config.volume));
    audio.play().catch(() => {});
  } catch (e) {
    console.warn("Audio error:", e);
  }
}

function getCopy(type) {
  switch (type) {
    case "follow": return { tpl: config.followText, sub: config.followSubtext };
    case "sub":    return { tpl: config.subText,    sub: config.subSubtext };
    case "resub":  return { tpl: config.resubText,  sub: "{message}" };
    case "gift":   return { tpl: config.giftText,   sub: config.giftSubtext };
    case "bits":   return { tpl: config.bitsText,   sub: "{message}" };
    case "raid":   return { tpl: config.raidText,   sub: config.raidSubtext };
    default:       return { tpl: config.followText, sub: "" };
  }
}

function enqueue(item) {
  if (!item || !ALERTS_META[item.type]) return;
  queue.push(item);
  next();
}

function next() {
  if (isPlaying || queue.length === 0) return;
  isPlaying = true;
  const item = queue.shift();
  renderAlert(item, () => {
    isPlaying = false;
    setTimeout(next, 280);
  });
}

function renderAlert(item, onDone) {
  const meta = ALERTS_META[item.type];
  const copy = getCopy(item.type);
  const data = {
    user: item.user || "MonitoCrack",
    amount: item.amount ?? (item.type === "bits" ? 500 : item.type === "raid" ? 25 : 1),
    months: item.months ?? 1,
    message: item.message ?? "",
  };

  stage.innerHTML = "";
  const card = document.createElement("div");
  card.className = "rpg-alert";
  card.style.setProperty("--accent", meta.accent);
  card.style.setProperty("--accent-dark", meta.accentDark);

  // Importante: no usar una variable llamada "subText" porque StreamElements reemplaza {subText} en el JS
  const renderedSubtitle = formatText(copy.sub || "", data, false).trim();
  const renderedMessage = formatText(copy.tpl, data, true);
  const imgUrl = `${config.baseUrl}/sprites/${item.type}.${config.spriteFormat}?t=${Date.now()}`;

  const subtitleHtml = renderedSubtitle
    ? '<div class="alert-subtext">' + renderedSubtitle + '</div>'
    : '';

  card.innerHTML =
    '<span class="rpg-corner tl"></span>' +
    '<span class="rpg-corner tr"></span>' +
    '<span class="rpg-corner bl"></span>' +
    '<span class="rpg-corner br"></span>' +
    '<div class="sprite-frame">' +
      '<img src="' + imgUrl + '" alt="' + escapeHtml(item.type) + ' monito pixel art" />' +
    '</div>' +
    '<div class="alert-body">' +
      '<span class="alert-badge">' + escapeHtml(meta.badge) + '</span>' +
      '<div class="alert-message">' + renderedMessage + '</div>' +
      subtitleHtml +
    '</div>' +
    '<span class="rpg-caret"></span>';

  stage.appendChild(card);
  void card.offsetWidth;
  card.classList.add("is-entering");
  playSound(item.type);

  const dur = config.durationMs || meta.durationMs;
  setTimeout(() => {
    card.classList.remove("is-entering");
    card.classList.add("is-leaving");
    setTimeout(() => {
      if (card.parentNode) card.parentNode.removeChild(card);
      onDone();
    }, 380);
  }, dur);
}

// Carga de campos configurables desde StreamElements
window.addEventListener("onWidgetLoad", (obj) => {
  const f = (obj.detail && obj.detail.fieldData) || {};
  if (f.baseUrl) config.baseUrl = String(f.baseUrl).replace(/\/+$/, "");
  if (f.spriteFormat) config.spriteFormat = f.spriteFormat;
  if (typeof f.volume === "number") config.volume = f.volume / 100;
  if (typeof f.durationSec === "number") config.durationMs = f.durationSec * 1000;
  if (f.followText) config.followText = f.followText;
  if (f.followSubtext) config.followSubtext = f.followSubtext;
  if (f.subText) config.subText = f.subText;
  if (f.subSubtext) config.subSubtext = f.subSubtext;
  if (f.resubText) config.resubText = f.resubText;
  if (f.giftText) config.giftText = f.giftText;
  if (f.giftSubtext) config.giftSubtext = f.giftSubtext;
  if (f.bitsText) config.bitsText = f.bitsText;
  if (f.raidText) config.raidText = f.raidText;
  if (f.raidSubtext) config.raidSubtext = f.raidSubtext;
});

// Eventos reales y pruebas (Emulate) de StreamElements
window.addEventListener("onEventReceived", (obj) => {
  const detail = obj.detail;
  if (!detail || !detail.event) return;
  const listener = detail.listener;
  const ev = detail.event;

  if (listener === "follower-latest") {
    enqueue({ type: "follow", user: ev.name });
  } else if (listener === "subscriber-latest") {
    if (ev.gifted || ev.bulkGifted) {
      enqueue({ type: "gift", user: ev.sender || ev.name, amount: ev.amount || 1 });
    } else if (Number(ev.amount) > 1) {
      enqueue({ type: "resub", user: ev.name, months: ev.amount, message: ev.message || "" });
    } else {
      enqueue({ type: "sub", user: ev.name, message: ev.message || "" });
    }
  } else if (listener === "cheer-latest") {
    enqueue({ type: "bits", user: ev.name, amount: ev.amount || 100, message: ev.message || "" });
  } else if (listener === "raid-latest") {
    enqueue({ type: "raid", user: ev.name, amount: ev.amount || 5 });
  }
});
