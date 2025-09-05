from fastapi import FastAPI
import uvicorn

app = FastAPI(title="WB Analytics Pro")

@app.get("/")
async def root():
    return {"message": "WB Analytics Pro запущен!"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
@app.get("/analyze/product/{nm_id}")
async def analyze_product(nm_id: int):
    """Анализ товара по артикулу Wildberries"""
    return {
        "nm_id": nm_id,
        "product_name": f"Товар {nm_id}",
        "views": 1500,
        "carts": 150,
        "orders": 50,
        "conversion": 3.33,
        "message": "Это тестовые данные. Подключите WB API для реальной статистики"
    }

@app.get("/keywords/{phrase}")
async def analyze_keywords(phrase: str):
    """Анализ ключевых фраз"""
    return {
        "phrase": phrase,
        "popularity": 85,
        "competition": "средняя",
        "recommendation": "Используйте в заголовке и описании"
    }
@app.get("/keywords/{phrase}")
async def analyze_keywords(phrase: str):
    """Анализ ключевых фраз"""
    return {
        "phrase": phrase,
        "popularity": 85,
        "position": 12,
        "competition": "средняя",
        "recommendation": "Добавьте в заголовок и описание"
    }

@app.get("/competitors/{nm_id}")
async def analyze_competitors(nm_id: int):
    """Анализ конкурентов"""
    return {
        "your_product": nm_id,
        "competitors": [
            {"nm_id": 123456, "price": 1999, "rating": 4.8},
            {"nm_id": 789012, "price": 2100, "rating": 4.5}
        ],
        "best_price": 1999
    }