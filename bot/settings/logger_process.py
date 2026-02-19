from logging import config as logging_config

from bot.settings import app_settings

LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s - %(name)s"
LOG_DEFAULT_HANDLERS = ["console", "file"]


LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "default": {"format": LOG_FORMAT},
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "default",
            "level": app_settings.logger_level,
            "stream": "ext://sys.stdout",
        },
        "file": {
            "class": "logging.FileHandler",
            "formatter": "default",
            "level": "WARNING",
            "filename": "app_errors.log",
            "encoding": "utf-8",
            "mode": "a",
        },
    },
    "loggers": {
        "bot": {
            "handlers": LOG_DEFAULT_HANDLERS,
            "level": app_settings.logger_level,
            "propagate": True,
        },
        "aiogram": {
            "handlers": LOG_DEFAULT_HANDLERS,
            "level": app_settings.logger_level,
            "propagate": True,
        },
    },
}

logging_config.dictConfig(LOGGING)
