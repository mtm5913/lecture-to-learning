FROM python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
WORKDIR /srv/lecture
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
COPY scripts/download_embedding_model.py ./scripts/download_embedding_model.py
RUN python scripts/download_embedding_model.py /opt/embedding-model
COPY fixtures ./fixtures
RUN useradd --uid 10001 --create-home lecture && mkdir /data && chown lecture:lecture /data
USER lecture
ENV LTL_VECTOR_ENABLED=1 LTL_EMBED_MODEL_PATH=/opt/embedding-model HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false PORT=8080 LTL_DB=/data/lecture.sqlite3 PYTHONDONTWRITEBYTECODE=1
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health',timeout=3)"
CMD ["python", "app/server.py"]
