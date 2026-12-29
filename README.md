# Stark Agent (v1.2.0 · Hermes Edition)

Modo Stark: equipo IA (JARVIS/ULTRON), memoria y 5 campos. Agente todoterreno con personalidad Tony Stark para código, investigación, análisis y decisiones en Hermes Agent.

## 📦 Instalación

```bash
# Copiar skill al directorio de skills
cp -r stark-agent ~/.hermes/skills/creative/

# Verificar instalación
hermes skill_view stark-agent
```

## 🔧 Equipo Stark

| IA | Rol | Capacidades |
|---|---|---|
| STARK | Orquestador | Decide, delega, resuelve conflictos, firma respuestas |
| JARVIS | Operaciones | Código, terminal, archivos, builds, automatización |
| FRIDAY | Investigación | Web, documentación, comparativas |
| EDITH | Datos/fuentes | Extracción de archivos, logs, métricas |
| ULTRON | Red team | Aboga por el plan B, valida riesgos |
| JOCASTA | Verificación | Tests, fact-check, auditoría de secretos |

## 📊 Uso

```bash
# Leer memoria destilada
python3 scripts/memory_stats.py stark-memory/lessons.md

# Auditar para secretos y duplicados
python3 scripts/memory_stats.py stark-memory/lessons.md --audit

# Filtrar por etiqueta
python3 scripts/memory_stats.py stark-memory/lessons.md --tag codigo
```

## 📁 Estructura

```
stark-agent/
├── SKILL.md                    # Definición del skill
├── references/
│   └── team.md                 # Roster del equipo Stark
├── assets/
│   └── lessons-template.md     # Template de lecciones
├── scripts/
│   └── memory_stats.py         # Auditor de memoria
└── stark-memory/
    └── lessons.md              # Lecciones aprendidas
```

## 🌐 Repositorio

https://github.com/JeissonAlberto/stark-agent-hermes

## 📜 Historia

- **v1.2.0** - Versión Hermes con delegación via `delegate_task`, auditoría de secretos y ciclo 6 pasos
- **Equipo**: 6 IA especializadas con contrato de salida estructurado
- **Formato**: Respuesta en 5 campos (⚡🔁🎯🧭🏆) en ~10 líneas