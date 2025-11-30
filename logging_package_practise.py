import logging

logger = logging.getLogger()

logger.setLevel(logging.DEBUG)

file_handler = logging.FileHandler("app.log",mode='w')

console_handler = logging.StreamHandler()

formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

logger.addHandler(file_handler)
logger.addHandler(console_handler)
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

logger.debug("this is a debug message")
logger.info("this is a info message")
logger.warning("this is a warning message")
logger.error("this is a error message")
logger.critical("this is a critical message")