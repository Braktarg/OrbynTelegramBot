import asyncio
import sys

# Python 3.10+ (incl. 3.14) no crea event loop en el hilo principal por defecto
if sys.version_info >= (3, 10):
    try:
        asyncio.get_event_loop()
    except RuntimeError:
        asyncio.set_event_loop(asyncio.new_event_loop())

from src.bot import main

if __name__ == "__main__":
    main()