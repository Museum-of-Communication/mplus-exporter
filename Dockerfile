FROM python:3.14-slim

ENV POETRY_VERSION=2.5.1 \
    POETRY_NO_INTERACTION=1 \
    POETRY_VIRTUALENVS_CREATE=false \
    PYTHONUNBUFFERED=1

RUN pip install --no-cache-dir "poetry==$POETRY_VERSION"

WORKDIR /app

COPY . .
RUN poetry install --no-root


ENTRYPOINT ["python"]
CMD ["img_export.py"]
