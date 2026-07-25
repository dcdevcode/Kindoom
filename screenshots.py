import asyncio
import io

from mss import mss
from PIL import Image


latest_frame: bytes | None = None


async def capture_loop() -> None:
    global latest_frame

    with mss() as screen:
        monitor = screen.monitors[1]

        while True:
            screenshot = screen.grab(monitor)

            image = Image.frombytes(
                "RGB",
                screenshot.size,
                screenshot.bgra,
                "raw",
                "BGRX",
            )

            buffer = io.BytesIO()
            image.save(buffer, format="JPEG", quality=50)

            latest_frame = buffer.getvalue()

            # Two screenshots per second
            await asyncio.sleep(0.5)
