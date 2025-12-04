# FROM ubuntu:24.04
FROM nvidia/cuda:12.0.0-cudnn8-devel-ubuntu22.04

RUN apt update

###############python
RUN ln -s /usr/bin/python3 /usr/bin/python
RUN apt -y install python3-pip
RUN python -m pip install uv

# COPY uv.lock /uv.lock
COPY pyproject.toml /pyproject.toml

RUN uv sync


COPY init.py /init.py
COPY server.py /server.py

RUN uv run /init.py


RUN mkdir /src

# EXPOSE 5432
# EXPOSE 8223

# ENTRYPOINT sh start.sh && /bin/bash
