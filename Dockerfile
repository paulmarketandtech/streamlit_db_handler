FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip3 install --upgrade pip
RUN pip3 install --no-cache-dir -r requirements.txt
EXPOSE 8501
CMD ["streamlit", "run", "Select_queries.py"]   
