// Configuración editable de tus alertas — Monito Pixel Art 16-bit
window.ALERT_CONFIG = {
  // Nombre de tu canal
  channelName: "Cualquiera98",
  // Volumen general (0.0 a 1.0)
  volume: 0.65,
  // Duración de cada alerta en milisegundos
  durationMs: 5500,
  // Usar APNG (máxima nitidez RGBA) o GIF
  spriteFormat: "apng",
  // Ruta relativa a assets desde /widget/
  assetsBase: "../assets",

  alerts: {
    follow: {
      badge: "NUEVO FOLLOWER",
      accent: "#4ade80",
      accentDark: "#15803d",
      template: "¡{user} se sumó a la selva! Gracias por el follow, genio",
      subtext: "Bienvenido al stream de Cualquiera98",
      durationMs: 4800,
    },
    sub: {
      badge: "NUEVA SUB",
      accent: "#facc15",
      accentDark: "#a16207",
      template: "¡{user} se suscribió! Qué crack, aguante la banda",
      subtext: "Nivel +1 en la selva",
      durationMs: 6000,
    },
    resub: {
      badge: "RESUB",
      accent: "#fb923c",
      accentDark: "#c2410c",
      template: "¡{user} renovó la sub por {months} meses! Un fenómeno",
      subtext: "{message}",
      durationMs: 6200,
    },
    gift: {
      badge: "SUB REGALADA",
      accent: "#f472b6",
      accentDark: "#be185d",
      template: "¡{user} regaló {amount} sub(s)! Tremendo capo",
      subtext: "Lluvia de regalos en el chat",
      durationMs: 6200,
    },
    bits: {
      badge: "BITS",
      accent: "#38bdf8",
      accentDark: "#0369a1",
      template: "¡{user} tiró {amount} bits!",
      subtext: "{message}",
      durationMs: 6000,
    },
    raid: {
      badge: "¡RAID!",
      accent: "#c084fc",
      accentDark: "#7e22ce",
      template: "¡Se pudre todo! {user} cae con {amount} raiders",
      subtext: "Abran paso a la manada",
      durationMs: 6800,
    },
  },
};
