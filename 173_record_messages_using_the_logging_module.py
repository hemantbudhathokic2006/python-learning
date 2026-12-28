# Question 173: Record messages using the logging module.

import logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logging.info("Program started")
logging.warning("Low disk space")
