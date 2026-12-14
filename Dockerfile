FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml README.md permit_intel_mcp.py ./
RUN pip install --no-cache-dir .
ENTRYPOINT ["python", "permit_intel_mcp.py"]
