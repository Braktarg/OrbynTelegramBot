# Agente de cualificación de leads — Orbyn

Bot de Telegram que recibe leads en texto libre, los evalúa con un LLM según el ICP de Orbyn y registra cada interacción en Google Sheets.

## Flujo

```
Usuario (Telegram) → Bot → OpenAI (ICP) → Respuesta en chat
                              ↓
                        Google Sheets (log)
```

## Requisitos

- Python 3.11+
- Cuenta de [Telegram BotFather](https://t.me/BotFather)
- API key de [OpenAI](https://platform.openai.com/)
- Proyecto en Google Cloud con Sheets API + cuenta de servicio

## Configuración rápida

### 1. Telegram

1. Abre [@BotFather](https://t.me/BotFather) → `/newbot`
2. Guarda el **token** y anota el **username** del bot (ej. `@orbyn_leads_bot`)

### 2. Google Sheets

1. Crea una hoja con columnas: `fecha`, `datos_recibidos`, `decision`, `motivo` (o déjalas vacías; el bot las crea).
2. En [Google Cloud Console](https://console.cloud.google.com/):
   - Crea un proyecto → habilita **Google Sheets API** y **Google Drive API**
   - **IAM → Cuentas de servicio** → crear → descargar JSON
3. Coloca el JSON en `credentials/google-service-account.json`
4. Comparte la hoja con el email de la cuenta de servicio (permiso **Editor**)
5. Copia el **ID de la hoja** de la URL: `https://docs.google.com/spreadsheets/d/ESTE_ID/edit`

### 3. Variables de entorno

```bash
cp .env.example .env
# Edita .env con tus valores
```

### 4. Instalar y ejecutar

```powershell
cd c:\Users\Niko\Desktop\Orbyn
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py
```

### Probar solo el LLM (sin Telegram)

```powershell
python scripts/test_qualifier.py "Startup SaaS, 3 personas, Barcelona, buscan CRM"
python scripts/test_qualifier.py "Consultora IT, 40 empleados, México, quieren IA en ventas"
```

## ICP evaluado

| Criterio | Regla |
|----------|--------|
| Sector | Servicios / consultoría |
| Tamaño | ≥ 5 empleados |
| Ubicación | España o Latinoamérica |
| Interés | Automatización o IA |

## Estructura

```
src/
  bot.py        # Handlers de Telegram
  qualifier.py  # Prompt + llamada OpenAI
  sheets.py     # Append a Google Sheet
  config.py     # Variables de entorno
run.py
```

## Despliegue (producción demo)

Para que Orbyn pruebe 24/7 sin tu PC encendida:

- **Railway / Render / Fly.io**: sube el repo, define las env vars, comando `python run.py`
- Alternativa: **n8n self-hosted** con webhook; este repo es la opción en código puro (más control del prompt)

## Entrega a Orbyn

Ver `ENTREGA.md` — plantilla de email, guion del vídeo y mejoras para producción.
