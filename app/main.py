from fastapi import FastAPI, Depends, HTTPException, Request, status
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from urllib.parse import urljoin

from . import crud, schemas, database, models

# ---------------------------------------------------------------------------
# Application setup
# ---------------------------------------------------------------------------

app = FastAPI(
    title="URL Shortener API",
    description="A simple URL shortener built with FastAPI & PostgreSQL.",
    version="1.0.0",
)


# ---------------------------------------------------------------------------
# Create tables on startup (for simplicity — production would use migrations)
# ---------------------------------------------------------------------------

@app.on_event("startup")
def on_startup():
    models.Base.metadata.create_all(bind=database.engine)


# ---------------------------------------------------------------------------
# Dependency
# ---------------------------------------------------------------------------

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------

@app.post("/shorten", response_model=schemas.URLResponse, status_code=status.HTTP_201_CREATED)
def shorten_url(payload: schemas.URLCreate, request: Request, db: Session = Depends(get_db)):
    """Accept a long URL and return a shortened URL."""
    url_obj = crud.create_url(db, str(payload.url))
    short_url = urljoin(str(request.base_url), url_obj.short_code)
    return schemas.URLResponse(short_url=short_url)


@app.get(
    "/{short_code}",
    responses={
        200: {"description": "Returns the original URL (JSON)"},
        307: {"description": "Redirects to the original long URL"},
        404: {"description": "Short URL not found"},
    },
)
def redirect_to_url(short_code: str, request: Request, db: Session = Depends(get_db)):
    """Redirect to the original URL for the given short code."""
    url_obj = crud.get_url_by_code(db, short_code)
    if not url_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Short URL not found",
        )
    # If the client explicitly asks for JSON (e.g. Swagger UI), return the
    # URL as a JSON payload instead of a redirect – this avoids the CORS
    # error that occurs when fetch() follows a redirect to an external domain.
    accept = request.headers.get("accept", "")
    if "application/json" in accept:
        return {"original_url": url_obj.long_url}
    return RedirectResponse(url=url_obj.long_url, status_code=status.HTTP_307_TEMPORARY_REDIRECT)
