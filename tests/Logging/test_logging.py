import logging

logger = logging.getLogger(__name__)

def test_logging(driver):

    logger.info("Starting test")
    logger.warning("This is a warning")
    logger.error("This is an error")
# hello