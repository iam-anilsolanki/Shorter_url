from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from . import models, utils


MAX_RETRIES = 5


def get_url_by_code(db: Session, code: str) -> models.URL | None:
    """Look up a URL entry by its short code."""
    return db.query(models.URL).filter(models.URL.short_code == code).first()


def create_url(db: Session, long_url: str) -> models.URL:
    """
    Create a shortened URL entry.

    Retries with a new code on the rare chance of a collision.
    """
    for attempt in range(MAX_RETRIES):
        code = utils.generate_short_code()
        if get_url_by_code(db, code):
            continue  # collision — try again

        db_url = models.URL(long_url=str(long_url), short_code=code)
        try:
            db.add(db_url)
            db.commit()
            db.refresh(db_url)
            return db_url
        except IntegrityError:
            db.rollback()  # race-condition collision — retry

    raise RuntimeError("Failed to generate a unique short code after several attempts")
