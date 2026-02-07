import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    CPU_THRESHOLD = int(os.getenv("CPU_THRESHOLD", 80))
    MEMORY_THRESHOLD = int(os.getenv("MEMORY_THRESHOLD", 80))
    LOG_FILE = os.getenv("LOG_FILE", "logs/system.log")

settings = Settings()