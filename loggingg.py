""""
import logging
logging.basicConfig(level=logging.DEBUG,
                    format=' %(asctime)s - %(levelname)s - %(message)s')
logging.debug("hi")
logging.info("hlo")
logging.warning("warning")
logging.error("error")
logging.critical("critical")
"""
#this is syntax

import logging
logging.basicConfig(level=logging.debug,format = '%(asctime)s - %{(levelname)s - %(message)s')