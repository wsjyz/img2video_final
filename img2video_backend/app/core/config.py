from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):
    APP_ENV: str = "dev"
    APP_NAME: str = "img2video_backend"
    API_V1_STR: str = "/api/v1"
    
    # Paths
    PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent.parent
    STORAGE_ROOT: Path = PROJECT_ROOT / "storage"
    EXPORT_ROOT: Path = PROJECT_ROOT / "exports"
    DATA_ROOT: Path = PROJECT_ROOT / "app" / "data"
    LOGS_ROOT: Path = PROJECT_ROOT / "logs"
    
    # Media paths
    MEDIA_ROOT: Path = STORAGE_ROOT / "media"
    
    # AI Settings
    EDGE_TTS_VOICE: str = "zh-CN-XiaoxiaoNeural"
    
    # Create directories if they don't exist
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        for path in [self.STORAGE_ROOT, self.EXPORT_ROOT, self.DATA_ROOT, self.LOGS_ROOT, self.MEDIA_ROOT]:
            path.mkdir(parents=True, exist_ok=True)


settings = Settings()
