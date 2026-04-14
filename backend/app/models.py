from pydantic import BaseModel

class Book(BaseModel):
    id: int
    title: str
    author: str
    image_url: str
    audio_url: str  # Ссылка на MP3
    summary: str