FROM python:3.10-slim
WORKDIR /app

COPY requirements.txt requirements.txt
RUN pip3 install -r requirements.txt
# pyromod pulls in original pyrogram and overwrites the fork - reinstall the fork last
RUN pip3 install --force-reinstall --no-deps pyrogrammod==2.4.1

COPY . .

CMD python3 main.py
