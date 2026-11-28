ARG BUILD_IMAGE=dhi.io/python:3.13-debian13-dev
ARG RUNTIME_IMAGE=dhi.io/python:3.13-debian13

FROM ${BUILD_IMAGE} AS build
WORKDIR /app
RUN python -m venv /app/venv
ENV PATH="/app/venv/bin:$PATH"
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

FROM ${RUNTIME_IMAGE}
WORKDIR /app
COPY --from=build /app/venv /app/venv
COPY app.py .
ENV PATH="/app/venv/bin:$PATH"
EXPOSE 8080
CMD ["python", "-m", "gunicorn", "-b", "0.0.0.0:8080", "app:app"]
