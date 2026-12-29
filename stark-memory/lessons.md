# Lecciones — stark-memory
<!-- Memoria de aprendizaje del proyecto. Máx 120 líneas / 30 entradas. Auditar con scripts/memory_stats.py --audit -->

## L-1 · 2026-12-29 · [decision]
- Regla: Responder en español con los 5 campos (⚡🔁🎯🧭🏆) en ~10 líneas, sin relleno.
- Evidencia: Configuración inicial de stark-agent v1.2.0.
- Ahorro: Evita reformateos y consumo innecesario de tokens.

## L-2 · 2026-12-29 · [codigo]
- Regla: Instalar skill Hermes desde tarball → extraer → crear SKILL.md → copy scripts/assets/references → git init → gh repo create --push.
- Evidencia: `gh repo create JeissonAlberto/stark-agent-hermes --public --push` desde el directorio del skill.
- Ahorro: Usar gh CLI en lugar de API manual; verificar gh auth status antes del push (evita tokens expirados).