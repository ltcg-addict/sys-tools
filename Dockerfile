# Use Python slim image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install dependencies for pyautogui
RUN apt-get update && apt-get install -y scrot python3-tk python3-dev && rm -rf /var/lib/apt/lists/*

# Set Python unbuffered mode
ENV PYTHONUNBUFFERED=1

# Copy requirements first for better caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the server code
COPY sys-tools_server.py .

# Create non-root user
RUN useradd -m -u 1000 mcpuser && \
    chown -R mcpuser:mcpuser /app

# Switch to non-root user
USER mcpuser

# Run the server
CMD ["python", "sys-tools_server.py"]
