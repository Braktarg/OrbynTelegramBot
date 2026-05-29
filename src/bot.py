import logging

from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

from src.config import TELEGRAM_BOT_TOKEN
from src.qualifier import qualify_lead
from src.sheets import log_lead

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

WELCOME = (
    "👋 *Agente de cualificación Orbyn*\n\n"
    "Envíame los datos de un lead en texto libre. Ejemplo:\n"
    "_Empresa de consultoría, 15 empleados, Madrid, quieren automatizar su proceso de ventas._\n\n"
    "Te responderé si encaja con nuestro ICP y registraré el lead."
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(WELCOME, parse_mode=ParseMode.MARKDOWN)


async def handle_lead(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    lead_text = (update.message.text or "").strip()
    if len(lead_text) < 10:
        await update.message.reply_text(
            "El mensaje es muy corto. Incluye sector, tamaño, ubicación e interés del lead."
        )
        return

    await update.message.reply_text("Analizando el lead…")

    try:
        result = qualify_lead(lead_text)
        log_lead(lead_text, result.decision, result.reason)
        await update.message.reply_text(
            result.telegram_reply,
            parse_mode=ParseMode.MARKDOWN,
        )
    except Exception:
        logger.exception("Error procesando lead")
        await update.message.reply_text(
            "Hubo un error al procesar el lead. Inténtalo de nuevo en unos minutos."
        )


def main() -> None:
    app = Application.builder().token(TELEGRAM_BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_lead))
    logger.info("Bot iniciado (polling)")
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()
