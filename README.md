# Transport Kompaniyasi Tizimi

OOP tamoyillari asosida yaratilgan avtomobil parki boshqaruv tizimi.

## Xususiyatlar
- **Maxfiylik:** `__fuel_level`, `__mileage` faqat ichki metodlar orqali o‘zgaradi
- `refuel()` — faqat **FleetManager** orqali
- `drive()` — **Driver** foydalanadi, lekin yonilg‘ini o‘zi o‘zgartira olmaydi
- Har 10 km = 1 litr yonilg‘i sarfi

## `main.py` — To'liq dastur
```bash
python main.py
