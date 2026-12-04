from __future__ import annotations
import os
from dataclasses import dataclass


def _ids(raw: str) -> set[int]:
    out: set[int] = set()
    for v in raw.split(","):
        v = v.strip()
        if v:
            try:
                out.add(int(v))
            except ValueError as exc:
                raise RuntimeError(f"ADMIN_IDS ichida noto'g'ri qiymat: {v}") from exc
    return out


@dataclass(frozen=True)
class Settings:
    bot_token: str
    admin_ids: set[int]
    database_path: str = "data/bot.sqlite3"
    support_username: str = ""
    default_lang: str = "uz"
    host: str = "0.0.0.0"
    port: int = 8080
    public_url: str = ""
    webhook_secret: str = ""
    provider_token: str = ""
    payme_merchant_id: str = ""
    payme_key: str = ""
    payme_test: bool = False
    click_service_id: str = ""
    click_merchant_id: str = ""
    click_secret_key: str = ""

    @property
    def bot_id(self) -> int:
        return int(self.bot_token.split(":", 1)[0])


def load_settings() -> Settings:
    e = os.getenv
    token = e("BOT_TOKEN", "").strip()
    if not token or ":" not in token:
        raise RuntimeError("BOT_TOKEN topilmadi. .env.example ni .env ga nusxalab tokenni kiriting.")
    admins = _ids(e("ADMIN_IDS", ""))
    if not admins:
        raise RuntimeError("ADMIN_IDS ga kamida bitta Telegram ID kiriting.")
    lang = e("DEFAULT_LANG", "uz")
    return Settings(
        bot_token=token,
        admin_ids=admins,
        database_path=e("DATABASE_PATH", "data/bot.sqlite3"),
        support_username=e("SUPPORT_USERNAME", "").strip().lstrip("@"),
        default_lang=lang if lang in ("uz", "ru") else "uz",
        host=e("HOST", "0.0.0.0"),
        port=int(e("PORT", "8080")),
        public_url=e("PUBLIC_URL", "").strip().rstrip("/"),
        webhook_secret=e("WEBHOOK_SECRET", "").strip(),
        provider_token=e("PAYMENT_PROVIDER_TOKEN", "").strip(),
        payme_merchant_id=e("PAYME_MERCHANT_ID", "").strip(),
        payme_key=e("PAYME_KEY", "").strip(),
        payme_test=e("PAYME_TEST", "0") == "1",
        click_service_id=e("CLICK_SERVICE_ID", "").strip(),
        click_merchant_id=e("CLICK_MERCHANT_ID", "").strip(),
        click_secret_key=e("CLICK_SECRET_KEY", "").strip(),
    )
