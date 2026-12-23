FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=8080
WORKDIR /app
RUN groupadd -g 10001 hub && useradd -u 10001 -g hub -M hub
COPY --chown=10001:10001 server.py /app/
COPY --chown=10001:10001 h2t-orchestrator /app/h2t-orchestrator
USER 10001:10001
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/healthz',timeout=3)"
CMD ["python", "server.py"]
