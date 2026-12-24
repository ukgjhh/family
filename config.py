import os

class Config:

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "welfareguide-development-key"
    )

    DATABASE = "database/welfare.db"

    DEBUG = True

    PROJECT_NAME = "WelfareGuide AI"

    PROJECT_VERSION = "1.0.0"

    UPLOAD_FOLDER = "uploads"

    MAX_CONTENT_LENGTH = 16 * 1024 * 1024

    DATABASE = "welfare_schemes.db"