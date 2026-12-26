(function () {
  const cfg = window.ALERT_CONFIG;
  const stage = document.getElementById("alert-stage");
  const params = new URLSearchParams(window.location.search);

  const queue = [];
  let isPlaying = false;
  let currentVolume = parseFloat(params.get("vol") ?? cfg.volume);
  if (Number.isNaN(currentVolume)) currentVolume = cfg.volume;

  const audioCache = {};

  function getSoundUrl(eventType) {
    return `${cfg.assetsBase}/sounds/${eventType}.mp3`;
  }

  function getSpriteUrl(eventType) {
    const ext = params.get("format") || cfg.spriteFormat || "apng";
    return `${cfg.assetsBase}/sprites/${eventType}.${ext}`;
  }

  function escapeHtml(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function formatTemplate(tpl, data, highlightUser = true) {
    const userHtml = highlightUser
      ? `<span class="highlight">${escapeHtml(data.user)}</span>`
      : escapeHtml(data.user);
    return escapeHtml(tpl)
      .replace(/\{user\}/g, userHtml)
      .replace(/\{amount\}/g, `<span class="highlight">${escapeHtml(data.amount)}</span>`)
      .replace(/\{months\}/g, `<span class="highlight">${escapeHtml(data.months)}</span>`)
      .replace(/\{message\}/g, escapeHtml(data.message || ""));
  }

  function playAlertSound(eventType) {
    if (currentVolume <= 0) return;
    try {
      const url = getSoundUrl(eventType);
      if (!audioCache[eventType]) {
        audioCache[eventType] = new Audio(url);
      }
      const audio = audioCache[eventType].cloneNode();
      audio.volume = Math.max(0, Math.min(1, currentVolume));
      audio.play().catch(() => {
        // Algunos navegadores bloquean autoplay hasta la primera interacción
      });
    } catch (e) {
      console.warn("No se pudo reproducir el sonido:", e);
    }
  }

  function enqueueAlert(payload) {
    if (!payload || !cfg.alerts[payload.type]) return;
    queue.push(payload);
    processQueue();
  }

  function processQueue() {
    if (isPlaying || queue.length === 0) return;
    isPlaying = true;
    const item = queue.shift();
    showAlert(item, () => {
      isPlaying = false;
      setTimeout(processQueue, 280);
    });
  }

  function showAlert(item, onDone) {
    const meta = cfg.alerts[item.type];
    const data = {
      user: item.user || "MonitoCrack",
      amount: item.amount ?? (item.type === "bits" ? 500 : item.type === "raid" ? 25 : 5),
      months: item.months ?? 6,
      message: item.message ?? "",
    };

    stage.innerHTML = "";
    const card = document.createElement("div");
    card.className = "rpg-alert";
    card.style.setProperty("--accent", meta.accent);
    card.style.setProperty("--accent-dark", meta.accentDark);

    const subText = formatTemplate(meta.subtext || "", data, false).trim();
    const imgSrc = `${getSpriteUrl(item.type)}?t=${Date.now()}`;

    card.innerHTML = `
      <span class="rpg-corner tl"></span>
      <span class="rpg-corner tr"></span>
      <span class="rpg-corner bl"></span>
      <span class="rpg-corner br"></span>
      <div class="sprite-frame">
        <img src="${imgSrc}" alt="${escapeHtml(item.type)} monito pixel art" />
      </div>
      <div class="alert-body">
        <span class="alert-badge">${escapeHtml(meta.badge)}</span>
        <div class="alert-message">${formatTemplate(meta.template, data)}</div>
        ${subText ? `<div class="alert-subtext">${subText}</div>` : ""}
      </div>
      <span class="rpg-caret"></span>
    `;

    stage.appendChild(card);
    // Forzar reflow para disparar animación limpia
    void card.offsetWidth;
    card.classList.add("is-entering");
    playAlertSound(item.type);

    const duration = item.durationMs || meta.durationMs || cfg.durationMs;
    setTimeout(() => {
      card.classList.remove("is-entering");
      card.classList.add("is-leaving");
      setTimeout(() => {
        if (card.parentNode) card.parentNode.removeChild(card);
        onDone();
      }, 380);
    }, duration);
  }

  // API pública para disparar alertas desde OBS / scripts / StreamElements
  window.triggerMonitoAlert = enqueueAlert;

  // Soporte postMessage (útil para iframes o integraciones externas)
  window.addEventListener("message", (ev) => {
    if (ev.data && ev.data.monitoAlert) {
      enqueueAlert(ev.data.monitoAlert);
    }
  });

  // Soporte básico para eventos nativos de StreamElements Custom Widget
  window.addEventListener("onEventReceived", (obj) => {
    const detail = obj.detail;
    if (!detail || !detail.event) return;
    const ev = detail.event;
    const map = {
      "follower-latest": "follow",
      "subscriber-latest": ev.gifted ? "gift" : (ev.amount > 1 ? "resub" : "sub"),
      "cheer-latest": "bits",
      "raid-latest": "raid",
    };
    const type = map[detail.listener];
    if (!type) return;
    enqueueAlert({
      type,
      user: ev.name || ev.sender || "Anónimo",
      amount: ev.amount,
      months: ev.amount,
      message: ev.message || "",
    });
  });

  // Disparo directo por query param: ?event=sub&user=Lucas&amount=5
  const initialEvent = params.get("event");
  if (initialEvent && cfg.alerts[initialEvent]) {
    enqueueAlert({
      type: initialEvent,
      user: params.get("user") || "LucasAR",
      amount: params.get("amount"),
      months: params.get("months"),
      message: params.get("message") || "¡Aguante el stream!",
    });
  }

  // Modo preview interactivo (?preview=1)
  if (params.get("preview") === "1") {
    document.body.classList.add("preview-mode");
    setupPreviewPanel();
  }

  function setupPreviewPanel() {
    const userInput = document.getElementById("p-user");
    const amountInput = document.getElementById("p-amount");
    const msgInput = document.getElementById("p-msg");
    const volSlider = document.getElementById("p-vol");
    const volLabel = document.getElementById("p-vol-val");

    volSlider.value = Math.round(currentVolume * 100);
    volLabel.textContent = `${volSlider.value}%`;
    volSlider.addEventListener("input", () => {
      currentVolume = volSlider.value / 100;
      volLabel.textContent = `${volSlider.value}%`;
    });

    document.querySelectorAll("[data-alert]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const type = btn.getAttribute("data-alert");
        enqueueAlert({
          type,
          user: userInput.value.trim() || "MonitoCrack",
          amount: Number(amountInput.value) || 5,
          months: Number(amountInput.value) || 6,
          message: msgInput.value.trim() || "¡Aguante el stream, capo!",
        });
      });
    });

    document.querySelectorAll("[data-bg]").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.body.classList.remove("bg-light", "bg-chroma");
        const mode = btn.getAttribute("data-bg");
        if (mode === "light") document.body.classList.add("bg-light");
        if (mode === "chroma") document.body.classList.add("bg-chroma");
      });
    });

    // Disparar una de bienvenida si no vino por query param
    if (!initialEvent) {
      setTimeout(() => {
        enqueueAlert({
          type: "follow",
          user: userInput.value.trim() || "NicoARG",
        });
      }, 300);
    }
  }
})();
