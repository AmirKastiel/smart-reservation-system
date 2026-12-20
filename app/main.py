from fastapi import FastAPI, Path

APP_NAME = "Smart Reservation System"
APP_VERSION = "0.1.0"

# Initialize the FastAPI application
app = FastAPI(
    title=APP_NAME, version=APP_VERSION)


# root endpoints
@app.get("/")
def root() -> dict[str, str]:
    return {"message": f"Welcome to {APP_NAME}"}


@app.get("/health")
def health() -> dict[str, str]:
    return {
        "status": "ok",
        "service": APP_NAME,
        "version": APP_VERSION,
    }


@app.get("/tables/{table_id}")
def tables(table_id: int = Path(ge=1)) -> dict[str, int]:
    return {
        "table_id": table_id
    }


@app.get("/reservations/{guest_count}")
def reservations(guest_count: int = Path(ge=1, le=20)) -> dict[str, int]:
    return {
        "guest_count": guest_count
    }
