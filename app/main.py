
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from fastapi.exceptions import RequestValidationError

from app.routers.automation import router

BASE_DIR = Path(__file__).resolve().parent


app = FastAPI(
    title="OrangeHRM Automation",
    description="Dashboard Driven OrangeHRM Automation",
    version="1.0.0"
)


# Connect static files
app.mount(
    "/static",
    StaticFiles(
        directory=str(BASE_DIR / "static")
    ),
    name="static"
)


# Register automation API endpoints
app.include_router(router)


# Handle validation errors without exposing submitted credentials
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):

    return JSONResponse(
        status_code=422,
        content={
            "detail": [
                {
                    "loc": error["loc"],
                    "msg": error["msg"],
                    "type": error["type"]
                }
                for error in exc.errors()
            ]
        }
    )


# Display frontend dashboard
@app.get("/")
def home():

    return FileResponse(
        BASE_DIR / "templates" / "index.html",
        media_type="text/html"
    )
