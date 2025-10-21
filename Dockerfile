# Use an official Python runtime as a parent image
# FROM python:3.10-slim # for local testing
FROM --platform=linux/amd64 python:3.10-slim as build

# Set the working directory in the container
WORKDIR /usr/src/app

# Copy the current directory contents into the container at /usr/src/app
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Run script.py when the container launches
CMD ["python", "main.py"]
