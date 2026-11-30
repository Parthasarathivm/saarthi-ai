import asyncio

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from agent.controller import run_agent
from browser.browser_manager import browser_manager

app = FastAPI(title="WebTask AI API")
run_lock = asyncio.Lock()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TaskRequest(BaseModel):
    task: str = Field(min_length=1, max_length=4000)


@app.get("/")
async def home():
    return {
        "status": "online",
        "message": "WebTask AI backend is running",
    }


@app.get("/health")
async def health():
    return {
        "status": "online",
        "browser_ready": browser_manager.is_ready(),
    }


@app.post("/run")
async def run_task(request: TaskRequest):
    if not request.task.strip():
        return {
            "success": False,
            "message": "Task is empty",
            "steps": [],
        }

    # One browser session at a time: prevents requests from closing
    # or replacing each other's Playwright page.
    async with run_lock:
        try:
            result = await run_agent(request.task.strip())
            return {
                "success": result.get("success") is True,
                "message": result.get("message", ""),
                "steps": result.get("steps", []),
            }
        except Exception as error:
            return {
                "success": False,
                "message": f"{type(error).__name__}: {error}",
                "steps": [],
            }
        finally:
            await browser_manager.close()


@app.on_event("shutdown")
async def shutdown_browser():
    await browser_manager.close()
