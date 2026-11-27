
# Assignment 2: Dockerize a Flask Application

## Requirements
- Python 3
- Docker Desktop or Docker Engine
- Git

## Application endpoints

- `/` returns `Hello from DevOps!`
- `/health` returns `{"status": "ok"}`
- `/version` returns `{"version": "1.0.0"}` (set via the `APP_VERSION` env var)

## Build the Docker image

```bash
docker build -t devops-flask-app .
```

## Run the container

```bash
docker run -d --name devops-flask-container -p 5000:5000 devops-flask-app
```

## Test the application

```bash
curl http://localhost:5000/
curl http://localhost:5000/health
```

Expected health response:

```json
{"status":"ok"}
```

## Run with Docker Compose

```bash
docker compose up -d --build
docker compose down
```

## Run tests locally

```bash
pip install -r requirements-dev.txt
pytest -v
```

## Stop the container

```bash
docker stop devops-flask-container
docker rm devops-flask-container
```

## Continuous integration

GitHub Actions runs on every push and pull request:

1. Runs the pytest unit tests.
2. Builds the Docker image and starts the container.
3. Checks the `/health`, `/` and `/version` endpoints.

## Bugs found and fixes

- Changed `FORM` to `FROM`.
- Changed `requirement.txt` to `requirements.txt`.
- Changed the host-to-container port mapping from
  `5000:8080` to `5000:5000`.
- Verified that Flask binds to `0.0.0.0:5000`.


## Improvements

- Pinned dependency versions and added `requirements-dev.txt`.
- Production server: the container now runs Gunicorn instead of the Flask dev server.
- Container runs as a non-root user and has a `HEALTHCHECK`.
- Added `/version` endpoint, configurable `PORT`, and pytest tests.
- Added `docker-compose.yml`, `.gitignore`, and a stricter `.dockerignore`.
- CI now runs tests before building the image.
