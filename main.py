
import logging
import sys

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

from config import settings
from bot import start, help


# ==========================================
# Logging Configuration
# ==========================================

logging.basicConfig(
    format=(
        "%(asctime)s | "
        "%(levelname)s | "
        "%(name)s | "
        "%(message)s"
    ),
    level=getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO),
    handlers=[
        logging.StreamHandler(sys.stdout),
    ],
)

logger = logging.getLogger("shoppilot.bot")


# ==========================================
# Error Handler
# ==========================================

async def error_handler(
    update: object,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    """Handle unexpected application errors."""

    logger.error(
        "Unhandled exception while processing update",
        exc_info=context.error,
    )


# ==========================================
# Application Setup
# ==========================================

def create_application() -> Application:
    """Create and configure the Telegram application."""

    if not settings.BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured.")

    application = (
        Application.builder()
        .token(settings.BOT_TOKEN)
        .build()
    )

    # Command handlers
    application.add_handler(
        CommandHandler("start", start.start_command)
    )

    application.add_handler(
        CommandHandler("help", help.help_command)
    )

    # Global error handler
    application.add_error_handler(error_handler)

    return application


# ==========================================
# Main Entry Point
# ==========================================

def main() -> None:
    """Start the Telegram bot."""

    try:
        application = create_application()

        logger.info("ShopPilot Telegram Bot is starting...")

        application.run_polling(
            allowed_updates=Update.ALL_TYPES,
            drop_pending_updates=False,
        )

    except KeyboardInterrupt:
        logger.info("Bot stopped by user.")

    except Exception:
        logger.exception("Failed to start ShopPilot Bot.")
        raise


if __name__ == "__main__":
    main()
