"""Standalone Hizb-grouped HD Quran Memorization Video Playlist App (`quran-list.a4o.uk`)."""
from __future__ import annotations

import json
import pathlib
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse, Response

ROOT = pathlib.Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
STATIC_DIR = ROOT / "static"

app = FastAPI(title="Quran Easy Save Video Playlist", version="1.0.0")


@app.get("/")
@app.get("/list")
@app.get("/playlist")
def index() -> FileResponse:
    return FileResponse(str(STATIC_DIR / "index.html"), headers={"Cache-Control": "no-cache"})


@app.get("/favicon.ico")
def favicon() -> Response:
    return Response(status_code=204)


@app.get("/health")
def health() -> JSONResponse:
    return JSONResponse({"ok": True, "service": "quran-list", "hizbs": [52, 53, 54, 55, 56]})


@app.get("/api/playlist")
def api_playlist() -> Response:
    fp = DATA_DIR / "playlist_manifest.json"
    if not fp.is_file():
        raise HTTPException(status_code=404, detail="Playlist manifest not found")
    data = json.loads(fp.read_text(encoding="utf-8"))
    for h_obj in data.get("hizbs") or []:
        for th in h_obj.get("thomons") or []:
            th["youtube_url"] = th.get("youtube_cdn") or ""
            th["youtube_ayoub_url"] = th.get("youtube_ayoub_cdn") or ""
            th["story_url"] = th.get("story_cdn") or ""
            th["story_ayoub_url"] = th.get("story_ayoub_cdn") or ""
    return JSONResponse(data, headers={"Cache-Control": "no-cache, must-revalidate"})
