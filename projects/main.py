# -------------------------------------------------
# ðŸš€ Phaseâ€‘3 FastAPI Scaffold â€“ main.py
# -------------------------------------------------
# 1ï¸âƒ£ Imports (Phaseâ€‘2 + Phaseâ€‘3)
# -------------------------------------------------
import os
import yaml
import logging

from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from groq import Groq

# Phaseâ€‘2 tool wrappers (pipeline)
from tools.video_tool import process_video
from tools.pose_tool import extract_keypoints
from tools.angle_tool import calculate_angle
from tools.confidence_tool import is_low_confidence
from tools.sprint_tool import run_sprint_analysis
from tools.llm_tool import translate_to_natural_language

# Phaseâ€‘3 agent & security modules
from agent.chat_router import router as chat_router
from security.rate_limit import rate_limiter as RateLimitMiddleware
from security.prompt_injection import PromptInjectionMiddleware

# -------------------------------------------------
# 2ï¸âƒ£ Logging â€“ pulled from config/app.yaml
# -------------------------------------------------
try:
    with open("config/app.yaml") as f:
        cfg = yaml.safe_load(f)
        logging.basicConfig(level=getattr(logging, cfg.get("log_level", "INFO")))
except Exception:
    logging.basicConfig(level=logging.INFO)

# -------------------------------------------------
# 3ï¸âƒ£ FastAPI application init
# -------------------------------------------------
app = FastAPI(title="Movement Analysis API")

# -------------------------------------------------
# 4ï¸âƒ£ Static UI mount (Phaseâ€‘2, unchanged)
# -------------------------------------------------
FRONTEND_DIRECTORY = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../frontend")
)
if os.path.isdir(FRONTEND_DIRECTORY):
    app.mount(
        "/static",
        StaticFiles(directory=FRONTEND_DIRECTORY),
        name="static",
    )

# -------------------------------------------------
# 5ï¸âƒ£ CORS middleware (Phaseâ€‘2)
# -------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------------------------
# 6ï¸âƒ£ SECURITY MIDDLEWARE (Phaseâ€‘3)
#     Order matters â€“ injection check first,
#     then rateâ€‘limit enforcement.
# -------------------------------------------------
app.add_middleware(PromptInjectionMiddleware)
app.add_middleware(RateLimitMiddleware)

# -------------------------------------------------
# 7ï¸âƒ£ AGENT (chat) ENDPOINTS (Phaseâ€‘3)
# -------------------------------------------------
app.include_router(chat_router, prefix="/api")

# -------------------------------------------------
# 8ï¸âƒ£ ORIGINAL /analyze ROUTE (Phaseâ€‘2 pipeline)
# -------------------------------------------------
@app.post("/analyze")
async def analyze(mode: str = Form(...), video: UploadFile = File(...)):
    """
    Full sprintâ€‘analysis pipeline.
    Returns a lowâ€‘confidence flag or structured analysis + feedback.
    """
    # 1ï¸âƒ£ Decode video
    video_bytes = await video.read()
    frames = await process_video(video_bytes)

    # 2ï¸âƒ£ Extract pose keypoints
    keypoints = await extract_keypoints(frames)

    # 3ï¸âƒ£ Quick confidence screen
    low_conf = await is_low_confidence(keypoints)
    if low_conf:
        return {"status": "low_confidence"}

    # 4ï¸âƒ£ Sprintâ€‘specific biomechanics
    analysis = await run_sprint_analysis(keypoints)

    # 5ï¸âƒ£ Translate to natural language (LLM call / fallback)
    feedback = await translate_to_natural_language(analysis, mode)

    return {"analysis": analysis, "feedback": feedback}