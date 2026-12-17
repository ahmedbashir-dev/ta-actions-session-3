import os

from dotenv import load_dotenv

load_dotenv()


def _str_to_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "on"}


class Config:
    BASE_URL = os.getenv("BASE_URL", "https://findmate.masterschool.com/auth")
    HEADLESS = _str_to_bool(os.getenv("HEADLESS", "false"))
    DEFAULT_TIMEOUT = int(os.getenv("DEFAULT_TIMEOUT", "10"))
    VISIBILITY_DEFAULT_TIMEOUT = int(os.getenv("VISIBILITY_DEFAULT_TIMEOUT", "5"))
    IS_INCOGNITO = int(os.getenv("IS_INCOGNITO", "0"))


config_obj = Config()
