# 08_logging.py - record what the program does, instead of print()
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%H:%M:%S",
    handlers=[
        logging.StreamHandler(),                              # console
        logging.FileHandler("app.log", encoding="utf-8"),     # file
    ],
)
logger = logging.getLogger(__name__)


def parse_priority(text: str) -> int:
    """Turn text into a priority 1-3, defaulting to 3."""
    logger.debug("Parsing priority %r", text)
    try:
        value = int(text)
    except ValueError:
        logger.warning("Bad priority %r, using default 3", text)
        return 3
    if not 1 <= value <= 3:
        logger.error("Priority %d out of range, using default 3", value)
        return 3
    return value


logger.info("Ticket service starting")
for text in ["1", "high", "7", "2"]:
    priority = parse_priority(text)
    logger.info("Priority %r -> %d", text, priority)

try:
    {}["missing"]
except KeyError:
    logger.exception("Lookup failed")

logger.info("Ticket service stopped")