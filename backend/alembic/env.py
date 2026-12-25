from logging.config import fileConfig

from sqlalchemy import engine_from_config, pool
from alembic import context
from sqlmodel import SQLModel

from app.config import settings
# import app.models  # noqa: F401 — ensure all table=True models are registered

config = context.config
config.set_main_option("sqlalchemy.url", str(settings.DATABASE_URL))

if config.config_file_name is not None: 
    fileConfig(config.config_file_name)

target_metadata = SQLModel.metadata