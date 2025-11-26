# Import Python Version 3.13
FROM python:3.11-slim

# Set Working Directory in the Container
WORKDIR /app

# Copy the dependencies file into the working directory
COPY requirements.txt .

# Install the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the Local Src Directory Content into the Working Directory
COPY . .

EXPOSE 3000

# Specify Command to run the container start
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "3000"]
