ENGINEER AI — SERVER DEPLOY PAKETI v1.4

Bu paket backendni Docker qo'llaydigan hostingga joylash uchun tayyorlangan.
U o'z-o'zidan internetga joylanmaydi. Hosting hisobi va AI provayder sozlamalari kerak.

FAYLLAR:
- main.py: FastAPI backend
- requirements.txt: Python kutubxonalari
- Dockerfile: hosting uchun ishga tushirish
- render.yaml: Render Blueprint sozlamasi
- .env.example: kerakli maxfiy sozlamalar nomlari

HOSTINGGA JOYLASHNING UMUMIY TARTIBI:
1. Ushbu papkani GitHub repositoryga joylash (yoki hosting qo'llaydigan usuldan foydalanish).
2. Hostingda yangi Web Service yarating va shu repositoryni tanlang.
3. Runtime sifatida Docker tanlang; Dockerfile loyiha ildizida turishi kerak.
4. Environment Variables / Secrets bo'limida quyidagilarni kiriting:
   AI_API_KEY = provayderdan olingan maxfiy kalit
   AI_API_URL = provayder bergan Chat Completions endpoint
   AI_MODEL = hisobingizda mavjud model nomi
   CORS_ORIGINS = avval test uchun *, keyin saytingiz domeni
5. Deploy tugagach, https://SIZNING-SERVER-MANZILINGIZ/api/health ni oching.
6. Javobda status=ok va ai_configured=true chiqsa, frontenddagi Server URL joyiga
   domenni kiriting, masalan https://sizning-server-manzilingiz.
7. Engineer AI ichida "Ulanishni tekshirish" tugmasini bosing.

XAVFSIZLIK:
- API kalitni menga, chatga, HTMLga yoki GitHub kodiga yubormang.
- Kalit faqat hostingning maxfiy Environment Variables/Secrets qismida bo'lsin.
- Hosting va AI provayderi yosh, to'lov va foydalanish shartlarini tekshirish uchun
  ota-ona yoki vasiy yordami kerak bo'lishi mumkin.
- CORS_ORIGINS ni ishga tushgach faqat frontend domeniga cheklang.
- Bepul hosting doimiy yoki bepul bo'lishiga kafolat yo'q; tarif va limitlarni hostingdan tekshiring.

TEKSHIRUV:
- /api/health: server holati
- /api/chat: AI suhbat endpointi
- Bu paket hali internetga deploy qilinmagan va real API kalit bilan sinovdan o'tkazilmagan.
