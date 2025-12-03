# import base image

FROM python:3.11-slim

# create a work directory
WORKDIR /app

# Copy our files and folders into the wrok directory created
COPY . /app

# Install the necessary indepencies
RUN pip install -r requirements.txt

# Expose the port to run on
EXPOSE 8000

# Run the application
CMD ["uvicorn", "deploy.inference:app", "--host", "0.0.0.0", "--port", "8000"]