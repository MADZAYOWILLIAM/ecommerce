from pydantic_settings import BaseSettings, SettingsConfigDict



_base_config = SettingsConfigDict(
    env_file="./.env", 
    env_file_encoding="utf-8",
    extra="ignore",
    env_ignore_empty=True
)




class DatbaseSettings(BaseSettings):
    POSTGRES_SERVER: str
    POSTGRES_PORT: int
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str

    model_config = _base_config


    @property
    def POSTGRES_URL(self) -> str:
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
class AppSettings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str

    model_config = _base_config


database_settings = DatbaseSettings()
app_settings = AppSettings()



