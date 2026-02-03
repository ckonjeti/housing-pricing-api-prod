FROM python:3.9-slim
WORKDIR /app
COPY main.py model.pkl requirements.txt ./
RUN pip install --no-cache-dir fastapi uvicorn scikit-learn pandas joblib
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8001"]