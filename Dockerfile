# Use official Python slim image as base
FROM python:3.10-slim

# Set working directory inside container
WORKDIR /app

# Copy the requirements file
COPY app/requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app/app.py .
COPY app/model.pkl .

# Expose port 5000 for Flask API
EXPOSE 5000

# Set environment variables for Flask
ENV FLASK_APP=app.py
ENV PYTHONUNBUFFERED=1

# Run the Flask application
CMD ["python", "app.py"]
