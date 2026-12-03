from app.config.settings import get_settings
from app.database.db import initialise_database
from app.logging_config import configure_logging
import logging

def main() -> None:
    settings = get_settings()
    configure_logging(settings.log_level)
    logger = logging.getLogger(__name__)

    initialise_database(settings.database_path)

    logger.info("Coding Progress Agent started.")
    logger.info("Environment: %s", settings.app_env)
    logger.info("Timezone: %s", settings.app_timezone)
    logger.info("Database initialised: %s", settings.database_path)
    print("\nCoding Progress Agent — Phase 1")
    print("Status: foundation initialised successfully")
    print("No platform data was fetched and no spreadsheet was modified.")

if __name__ == "__main__":
    main()
