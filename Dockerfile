# ---- Stage 1: Build and install everything securely ----
FROM python:3.10-slim as builder

WORKDIR /app
COPY . .

RUN pip install --upgrade pip && \
    pip install --no-cache-dir flask scikit-learn numpy && \
    pip freeze > requirements.txt

# ---- Stage 2: Use Chainguard Python with all installed packages ----
FROM cgr.dev/chainguard/python:latest

WORKDIR /app
COPY --from=builder /app /app
COPY --from=builder /usr/local/lib/python3.10 /usr/local/lib/python3.10
COPY --from=builder /usr/local/bin /usr/local/bin
COPY --from=builder /usr/local/lib/libpython3.10.so.1.0 /usr/local/lib/libpython3.10.so.1.0

# Ensure correct path to Python and packages
ENV PATH="/usr/local/bin:$PATH"

# Expose only the unified port
EXPOSE 8080

# Automatically run API server
ENTRYPOINT ["python3"]
CMD ["main.py", "--api-server"]
