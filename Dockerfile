# 1. Pull an official, lightweight Linux image pre-installed with Python 3.11
FROM python:3.11-slim

# 2. Set an internal system setting to prevent Python from writing .pyc files to disk
ENV PYTHONDONTWRITEBYTECODE=1

# 3. Set an internal system setting to force Python to print logs instantly to the console
ENV PYTHONUNBUFFERED=1

# 4. Create and set our main working directory folder inside the isolated Linux container
WORKDIR /code

# 5. Copy your local requirements.txt dependency file into the container working folder
COPY requirements.txt /code/requirements.txt

# 6. Run the Linux terminal command to install all your Python backend libraries at once
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# 7. Copy all of your actual application python files into the container working folder
COPY ./app /code/app

# 8. Inform the cloud platform that this container listens for traffic on network port 8000
EXPOSE 8000

# 9. Specify the final command to launch your live production ASGI server using Uvicorn
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]