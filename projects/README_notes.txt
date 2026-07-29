***NOTE:***
1ï¸âƒ£  Open the existing main.py (the file that already starts your FastAPI app).
2ï¸âƒ£  Paste the **NEW IMPORTS** block (the one that starts with import yaml, logging â€¦) **just before** the line pp = FastAPI(title=\"Movement Analysis API\").
3ï¸âƒ£  Paste the **SECURITY MIDDLEWARE** block (pp.add_middleware(PromptInjectionMiddleware)) **right after** the existing CORS middleware.
4ï¸âƒ£  Paste the **ROUTER INCLUSION** line (pp.include_router(chat_router, prefix=\"/api\")) **at the end** of the file (but before the if __name__ == \"__main__\": guard if present).

If you follow those three insertions, you get:
   â€¢ /api/tools   â†’ returns all sprintâ€‘related tools
   â€¢ /api/chat    â†’ conversational endpoint (stubbed for now)
   â€¢ Rateâ€‘limiting & injection protection on the new routes
   â€¢ All existing /analyze functionality untouched.

After editing main.py, run the app with uvicorn main:app --reload.  Everything should start without errors.

---"

Write-File "config/README.txt" @"
These two YAML files provide environment defaults for the AI agent:
* **config/llm.yaml** â€“ selects which LLM provider to use (Groq, OpenAI, Anthropic, or Gemini) and the associated API key environment variable.
* **config/app.yaml** â€“ sets host, port, static UI path, CORS, rateâ€‘limit, and log level.

They are read automatically when the FastAPI app starts (see the three inserts in main.py above).
