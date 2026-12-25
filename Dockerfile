FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -e '.[ui,hydraulics]'
EXPOSE 8501
CMD ["streamlit","run","src/aqua_leak/dashboard.py","--server.address=0.0.0.0"]
