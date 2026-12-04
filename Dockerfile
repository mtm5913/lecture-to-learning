FROM python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
WORKDIR /srv/lecture
COPY app ./app
COPY fixtures ./fixtures
RUN useradd --uid 10001 --create-home lecture && mkdir /data && chown lecture:lecture /data
USER lecture
ENV PORT=8080 LTL_DB=/data/lecture.sqlite3 PYTHONDONTWRITEBYTECODE=1
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health',timeout=3)"
CMD ["python", "app/server.py"]
