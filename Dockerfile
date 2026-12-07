
# Use Python base image
FROM python:3.12-slim

# Configure Python environment
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /app

# Configure persistent database location
ENV DB_PATH=/app/data/ecommerce.db
RUN mkdir -p /app/data

# Copy dependency file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py database.py ./
COPY templates/ templates/
COPY static/ static/

# Expose application port
EXPOSE 5000

# Start the application
CMD ["sh", "-c", "python database.py && python -m flask --app app run --host=0.0.0.0 --port=5000"]
