FROM python:3.8-slim

ADD ./requirements.txt /app/requirements.txt
RUN pip install  -r /app/requirements.txt
RUN pip install pymongo
WORKDIR /app
ADD . .

ENTRYPOINT [ "python" ]
CMD ["app.py"]


