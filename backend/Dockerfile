FROM python:3.13-slim

# setting the working directory
WORKDIR /app

# copying all files to the container
COPY . .

# installing the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# running the Flask app with gunicorn on port 7860
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:7860", "app:lead_predictor_api"]
