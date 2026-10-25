# syntax=docker/dockerfile:1
# Container image for the sample app, built and published by lesson 08 (CD).
FROM python:3.12-slim
# Run as an unprivileged user.
RUN useradd --system --uid 10001 --no-create-home app
WORKDIR /app
# Install the package without development tools.
COPY pyproject.toml ./
COPY src ./src
RUN pip install --no-cache-dir . && rm -rf /app/src /app/pyproject.toml
USER 10001
# Read text from standard input by default: echo "some text" | docker run -i image
ENTRYPOINT ["python", "-m", "textstats"]
CMD ["-"]
