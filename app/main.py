import asyncio
import logging

from dotenv import load_dotenv

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)-7s | %(name)s | %(message)s")

from app.bot import BotApp  # noqa: E402
from app.config import load_settings  # noqa: E402


async def main() -> None:
    await BotApp(load_settings()).run()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
