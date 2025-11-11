from __future__ import annotations

from pathlib import Path
from typing import List

from fastapi import APIRouter, UploadFile, File

from ...core.prompt_loader import load_prompt_objects
from ...core.test_loader import load_testcase_objects

router = APIRouter()

DATA_PROMPTS_DIR = Path("data/prompts")
DATA_TESTS_DIR = Path("data/tests")
DATA_PROMPTS_DIR.mkdir(parents=True, exist_ok=True)
DATA_TESTS_DIR.mkdir(parents=True, exist_ok=True)


@router.get("/prompts")
async def list_prompts():
    return [p.__dict__ for p in load_prompt_objects()]


@router.get("/tests")
async def list_tests():
    return [t.__dict__ for t in load_testcase_objects()]


@router.post("/prompts/upload")
async def upload_prompts(file: UploadFile = File(...)) -> dict:
    content = await file.read()
    target = DATA_PROMPTS_DIR / file.filename
    target.write_bytes(content)
    return {"status": "ok", "filename": file.filename}


@router.post("/tests/upload")
async def upload_tests(file: UploadFile = File(...)) -> dict:
    content = await file.read()
    target = DATA_TESTS_DIR / file.filename
    target.write_bytes(content)
    return {"status": "ok", "filename": file.filename}
