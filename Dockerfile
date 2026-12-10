FROM python:3.12-slim

WORKDIR /app

COPY pyproject.toml ./
COPY app ./app

RUN pip install --no-cache-dir .

ENV MEAL_PLANNER_DATA_DIR=/app/data
ENV PORT=5001

EXPOSE 5001

CMD ["python", "-m", "app.cli", "run"]
