# Ending Soon · Amanecer

1. Iniciá [Stream Manager 0.8.0](../../README.md) antes del directo y conectá Twitch.
2. Creá en OBS una escena con una fuente de navegador de **1920 × 1080** y la URL `http://127.0.0.1:3098/final`. El [HTML](index.html) requiere el servidor local.
3. En la pestaña OBS del panel asigná **Ending Soon** a esa escena y guardá el automático. También podés elegir el destino manual en Twitch.
4. Si querés una despedida escrita, activá la opción en Kualqui. Probala en vista privada antes de habilitar la publicación. El envío público se intenta como máximo una vez por directo.

## Créditos

Mientras está conectado, el servidor reúne los eventos recibidos durante el directo, incluso en otras escenas. No recupera el chat anterior a la conexión. Los nombres se agrupan por participación, moderación, seguidores, suscripciones, regalos, bits y raids recibidas. Un mensaje alcanza para participar. Se excluyen la cuenta del canal y los bots reconocidos.

Las categorías vacías se omiten. Siempre queda el agradecimiento a quienes miran en silencio. El tiempo se calcula desde el inicio del directo informado por Twitch. El archivo local `amanecer-v1.json` permite recuperar los créditos del mismo directo tras reiniciar. Guarda nombres y datos de sesión sin el texto de los mensajes.

## Despedida y barco

Kualqui se duerme a los 15 segundos y puede saludar cuando alguien escribe «chau», «adiós», «nos vemos» o «buenas noches». El barco sigue recorriendo la bahía.

| Acción del dueño | Resultado |
|---|---|
| `!barco canal` | Anticipa la animación con el nombre de destino |
| `!barco` | Cancela la animación y vuelve a los créditos |

Estos comandos solo cambian la escena visual. Para hacer una raid real usá Twitch. Si llega el aviso de una raid saliente con Ending Soon activo, la escena muestra el destino. Para asegurarte de que se vea antes de salir, usá el comando anticipado.
