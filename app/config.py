from pydantic_settings import BaseSettings, SettingsConfigDict

# We create a container (a class) to hold our configuration settings
# By inheriting from "BaseSettings", this class automatically knows how to
# search the computer for an environment file and read its contents.
class Settings(BaseSettings):

    APP_NAME: str
    DEBUG: bool
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    DATABASE_URL: str

    # This special sub_configuration tells pydantic exactly WHERE to look for the file.
    # ".env_file='.env'" means look in the root folder for a file named .env
    # "extra='ignore'" means if there are variables in the .env file we didn't list above, ignore them.
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

# Finally we instantiate the class. This actuallly triggers pydantic to read the .env file.
# Now, other files can simply import this "settings"
settings = Settings()
