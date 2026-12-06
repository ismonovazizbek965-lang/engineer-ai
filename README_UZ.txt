ENGINEER AI BACKEND v1.2

Render sozlamalari:
Build Command: pip install -r requirements.txt
Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT

Environment Variables (Render > Environment):
AI_API_KEY = maxfiy API kalit
AI_API_URL = provayder Chat Completions endpoint manzili
AI_MODEL = provayderdagi model nomi
CORS_ORIGINS = * (sinov uchun; productionda sayt domeni)

Tekshiruv: GET /api/health va POST /api/chat

MUHIM: HTTP 429 API hisobidagi limit/kredit masalasidir. Kod buni tuzata olmaydi.
API kalitini HTML faylga, chatga yoki ommaviy GitHub repositoryga yozmang.
ChatGPT obunasi API kreditlarini avtomatik bermaydi.
