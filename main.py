import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from transformers import pipeline
from contextlib import asynccontextmanager
import os

# ---------------------------------------------------------
# 1. GLOBAL MODEL DEPOSU
# Modeli burada tutacağız.
# ---------------------------------------------------------
ml_models = {}

# ---------------------------------------------------------
# 2. LIFESPAN MANAGER (Modern Startup Logic)
# Uygulama başlarken modeli yükler, kapanırken temizler.
# ---------------------------------------------------------
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("\n[INFO] Model yükleniyor...")
    
    # ORTAM DEĞİŞKENİNDEN YOLU AL
    # Docker bize "MODEL_PATH" diye bir değişken verecek.
    # Eğer vermezse varsayılan olarak internetten çekecek (d4data/...)
    model_path = os.getenv("MODEL_PATH", "d4data/biomedical-ner-all")
    
    print(f"[INFO] Model kaynağı: {model_path}")

    try:
        ml_models["ner_pipeline"] = pipeline(
            "ner", 
            model=model_path, 
            tokenizer=model_path, # Tokenizer da aynı yerden
            aggregation_strategy="simple"
        )
        print("[INFO] Model hazır!\n")
    except Exception as e:
        print(f"[ERROR] Hata: {e}")
    
    yield
    ml_models.clear()
# ---------------------------------------------------------
# 3. UYGULAMA TANIMI
# ---------------------------------------------------------
app = FastAPI(
    title="Farmakovijilans NER API",
    version="2.0",
    description="Biyomedikal metinlerden ilaç ve yan etki tespiti yapan AI servisi.",
    lifespan=lifespan # Lifespan'i buraya bağlıyoruz
)

# ---------------------------------------------------------
# 4. DATA MODELLERİ (Schemas)
# ---------------------------------------------------------
class PVRequest(BaseModel):
    text: str
    # Swagger UI'da örnek görünmesi için:
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "text": "The patient experienced severe dizziness and nausea after taking 500mg of Ibuprofen."
                }
            ]
        }
    }

class Entity(BaseModel):
    word: str
    entity_group: str
    score: float

class PVResponse(BaseModel):
    entities: list[Entity]

# ---------------------------------------------------------
# 5. ENDPOINT (Tahmin Servisi)
# ---------------------------------------------------------
@app.post("/predict", response_model=PVResponse)
async def predict(request: PVRequest):
    # Modelin yüklü olup olmadığını kontrol et
    if "ner_pipeline" not in ml_models:
        raise HTTPException(status_code=503, detail="Model şu an hizmet veremiyor (Yüklenmedi).")
    
    try:
        pipeline = ml_models["ner_pipeline"]
        
        # Tahmin yap
        raw_results = pipeline(request.text)
        
        # Sonuçları işle
        clean_entities = []
        for item in raw_results:
            entity = Entity(
                word=item['word'],
                entity_group=item['entity_group'],
                score=item['score']
            )
            clean_entities.append(entity)
            
        return PVResponse(entities=clean_entities)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Tahmin sırasında hata: {str(e)}")

# ---------------------------------------------------------
# 6. ÇALIŞTIRMA BLOĞU
# ---------------------------------------------------------
if __name__ == "__main__":
    # Host 0.0.0.0 olmalı ki Docker içinden dışarı erişilebilsin
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)