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

## L-3 · 2026-12-29 · [integracion]
- Regla: Crear agente standalone requiere: SOUL.md, config.yaml, memories/MEMORY.md, skills/creative/<skill>.
- Evidencia: Agente stark creado en ~/.hermes/profiles/stark/ con skill stark-agent integrado.
- Ahorro: Reutilizar skill existente vs crear desde cero; evita duplicación de código.