import os
import sys
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse, FileResponse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models import EstimateInput
from estimator import run_estimate
from tables import pec_tables, nec_tables

app = FastAPI(title="AI Electrical Estimator", version="1.0.0")


@app.post("/api/estimate")
async def estimate(data: EstimateInput):
    try:
        result = await run_estimate(data)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/tables/{standard}")
async def get_tables(standard: str = "PEC"):
    if standard.upper() == "PEC":
        return JSONResponse(content=pec_tables.get_tables_data())
    elif standard.upper() == "NEC":
        return JSONResponse(content=nec_tables.get_tables_data())
    else:
        raise HTTPException(status_code=400, detail="Standard must be PEC or NEC")


@app.get("/api/health")
async def health():
    return {"status": "ok"}


frontend_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "frontend")

@app.get("/tables")
async def serve_tables():
    tables_file = os.path.join(frontend_path, "tables.html")
    if os.path.isfile(tables_file):
        return FileResponse(tables_file)
    return JSONResponse({"error": "tables.html not found"}, status_code=404)

if os.path.isdir(frontend_path):
    app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")
