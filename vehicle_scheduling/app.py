from fastapi import FastAPI

from logging_middleware.middleware import LoggingMiddleware


app = FastAPI(
    title="Vehicle Scheduling Service"
)

app.add_middleware(LoggingMiddleware)


@app.get("/")
async def root():
    return {
        "message": "Vehicle Scheduling Service Running"
    }