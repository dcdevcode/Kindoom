import asyncio
from contextlib import asynccontextmanager
from pathlib import Path

import uvicorn
from fastapi import FastAPI, Response
from fastapi.responses import FileResponse

import screenshots

BASE_DIR = Path(__file__).resolve().parent


@asynccontextmanager
async def lifespan(_: FastAPI):
    capture_task = asyncio.create_task(screenshots.capture_loop())
    try:
        yield
    finally:
        capture_task.cancel()
        try:
            await capture_task
        except asyncio.CancelledError:
            pass


app = FastAPI(lifespan=lifespan)


def run_server(host: str = "0.0.0.0", port: int = 8000) -> None:
    uvicorn.run(app, host=host, port=port, log_level="warning")


@app.get("/")
async def index() -> FileResponse:
    return FileResponse(BASE_DIR / "index.html")


@app.get("/frame.jpg")
async def frame() -> Response:
    if screenshots.latest_frame is None:
        return Response(status_code=503)

    return Response(
        content=screenshots.latest_frame,
        media_type="image/jpeg",
        headers={
            "Cache-Control": "no-store, no-cache, must-revalidate",
        },
    )
