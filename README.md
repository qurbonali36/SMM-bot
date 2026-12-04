# 📱 Social Media Services Bot (Telegram Widgets + Mini App + To'lovlar)

Telegram **Bot API 10.4 vidjetlari**, **Mini App**, **Click / Payme / Telegram invoice / karta-chek** to'lovlari va **to'liq bot ichidagi admin paneli** bilan ishlaydigan professional bot.

## Imkoniyatlar
**Mijoz:** til tanlash (UZ/RU) · vidjet-katalog (+ tugmali zaxira) · Mini App · havola tekshiruvi · promo-kod · buyurtma tasdiqlash · 4 xil to'lov · buyurtmalar tarixi · avtomatik eslatma va bekor qilish.

**Admin (`/admin`)** — xizmatlar, platformalar, kartalar, to'lov usullari, cheklar, buyurtmalar, promo-kodlar, foydalanuvchilar, xabar yuborish, sozlamalar, majburiy obuna, adminlar va zaxira boshqaruvi.

**Avtomatika:** to'lanmagan buyurtma eslatmasi va avto-bekor, kunlik hisobot, kunlik DB zaxirasi, eski holatlarni tozalash.

## Ishga tushirish
```bash
cp .env.example .env      # BOT_TOKEN va ADMIN_IDS ni to'ldiring
pip install -r requirements.txt
python -m app.main
# yoki: docker compose up -d --build
```
Mini App va Click/Payme uchun **HTTPS domen** kerak: `PUBLIC_URL=https://bot.example.uz` va Nginx/Caddy orqali `PORT` (8080) ga proksi qiling. Webhook rejimi uchun `WEBHOOK_SECRET` kiriting (bo'sh bo'lsa long polling).

## To'lovlarni ulash
1. **Karta + chek** — admin paneldan karta qo'shing.
2. **Payme** — merchant Endpoint: `https://DOMEN/payme`; `.env`: `PAYME_MERCHANT_ID`, `PAYME_KEY` (`PAYME_TEST=1` — test).
3. **Click** — Prepare va Complete URL: `https://DOMEN/click`; `.env`: `CLICK_SERVICE_ID`, `CLICK_MERCHANT_ID`, `CLICK_SECRET_KEY`.
4. **Telegram invoice** — BotFather Payments tokenini `PAYMENT_PROVIDER_TOKEN` ga kiriting.

## Testlar
`python -m unittest discover -s tests -t .`

Jonli Telegram, Payme va Click serveriga ulanish deployment muhitida test qilinishi kerak. Faqat qonuniy xizmatlar uchun mo'ljallangan; soxta obunachi/layk sotish kiritilmagan. Parol va kodlar so'ralmaydi.
