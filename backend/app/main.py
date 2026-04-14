from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.models import Book

app = FastAPI(title="Blinkist Prototype API")

# Разрешаем CORS для Flutter (эмулятор/устройство)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В продакшене указать конкретные домены
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Хардкод-данные: 3 книги
BOOKS = [
    Book(
        id=1,
        title="Атомные привычки",
        author="Джеймс Клир",
        image_url="https://m.media-amazon.com/images/I/81F90H7hnML._AC_UF1000,1000_QL80_.jpg",
        audio_url="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3",  # Тестовый MP3
        summary="Маленькие изменения приводят к большим результатам. Книга о том, как формировать полезные привычки и избавляться от вредных через микро-шаги. Автор объясняет, что успех — это не результат одной грандиозной цели, а следствие ежедневных небольших действий."
    ),
    Book(
        id=2,
        title="Думай и богатей",
        author="Наполеон Хилл",
        image_url="https://m.media-amazon.com/images/I/71UypkUjStL._AC_UF1000,1000_QL80_.jpg",
        audio_url="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-2.mp3",
        summary="Классика литературы по саморазвитию. Хилл исследует принципы успеха 500 самых богатых людей своего времени и выводит формулу достижения финансового благополучия через мышление, веру и настойчивость."
    ),
    Book(
        id=3,
        title="Поток",
        author="Михай Чиксентмихайи",
        image_url="https://m.media-amazon.com/images/I/71QKQ9mwV7L._AC_UF1000,1000_QL80_.jpg",
        audio_url="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-3.mp3",
        summary="Что делает людей счастливыми? Состояние 'потока' — полной поглощённости деятельностью. Книга о том, как находить радость в работе, хобби и повседневной жизни через осознанное управление вниманием."
    ),
]

@app.get("/api/books", response_model=list[Book])
async def get_books():
    """Возвращает список книг"""
    return BOOKS

@app.get("/api/books/{book_id}", response_model=Book)
async def get_book(book_id: int):
    """Возвращает книгу по ID"""
    book = next((b for b in BOOKS if b.id == book_id), None)
    if not book:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.get("/health")
async def health():
    """Проверка работоспособности"""
    return {"status": "ok"}