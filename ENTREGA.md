# Checklist de entrega — sales@orbyn.ai

## Antes de enviar

- [ ] Bot creado en @BotFather y `python run.py` en ejecución (local o cloud)
- [ ] Google Sheet recibiendo filas al enviar un mensaje de prueba
- [ ] Vídeo de ~1 min grabado (Loom / OBS / móvil)
- [ ] Repo en GitHub (público o con acceso invitado)

---

## Plantilla de email

**Para:** sales@orbyn.ai  
**Asunto:** Demo agente cualificación leads — [Tu nombre]

Hola,

Adjunto la demo del agente de cualificación de leads:

1. **Bot de Telegram:** @TU_BOT_USERNAME
2. **Repositorio:** https://github.com/TU_USUARIO/orbyn-lead-qualifier
3. **Vídeo (1 min):** [enlace Loom / Drive / YouTube]
4. **Mejoras para producción real:**
   - Añadiría rate limiting y cola de mensajes (Redis/SQS) para absorber picos sin duplicar filas en Sheets ni disparar costes de API en bursts.
   - Endurecería el prompt con salida JSON validada por esquema (Pydantic) y un filtro previo que ignore instrucciones embebidas en el texto del lead (anti prompt-injection), además de logs estructurados y alertas si falla Sheets u OpenAI.
   - Separaría secretos en un vault, rotaría tokens, usaría webhook de Telegram con HTTPS en lugar de polling, y monitorizaría coste por lead y latencia p95.

Quedo atento a vuestras pruebas.

Saludos,  
[Tu nombre]

---

## Guion del vídeo (~60 segundos)

| Seg | Qué mostrar | Qué decir |
|-----|-------------|-----------|
| 0–10 | Pantalla del bot en Telegram | "Este bot recibe un lead en texto libre por Telegram." |
| 10–25 | Pegar ejemplo: *"Empresa de consultoría, 15 empleados, Madrid, quieren automatizar ventas"* | "OpenAI analiza sector, tamaño, ubicación e interés según el ICP de Orbyn." |
| 25–40 | Respuesta ✅ CUALIFICADO + motivo | "Responde en el mismo chat si cualifica o no, con el razonamiento." |
| 40–55 | Google Sheet con nueva fila | "Cada lead queda registrado con fecha, datos, decisión y motivo." |
| 55–60 | Terminal con `python run.py` o dashboard cloud | "Está en Python; se puede desplegar en Railway o similar." |

---

## Pruebas sugeridas para el evaluador

| Mensaje | Resultado esperado |
|---------|-------------------|
| Consultoría, 15 empleados, Madrid, automatizar ventas | CUALIFICADO |
| Startup SaaS, 3 empleados, Barcelona, CRM | NO (pocos empleados) |
| Fábrica industrial, 200 empleados, Alemania, robots | NO (sector/ubicación) |
| Agencia marketing, 8 personas, Buenos Aires, IA en reporting | CUALIFICADO |

---

## Las 3 frases de producción (copiar al email)

1. **Errores y resiliencia:** Cola asíncrona + reintentos con backoff si falla OpenAI o Sheets; el usuario recibe ack inmediato y no pierde leads en caídas parciales.
2. **Seguridad:** Validación de esquema en la salida del LLM, sanitización del input y reglas fijas en código para criterios binarios (empleados ≥ 5, países permitidos) como segunda capa anti alucinación e injection.
3. **Costes y operación:** Límite de tokens, modelo mini por defecto, dashboard de coste/lead, y alertas si la tasa de error supera umbral.
