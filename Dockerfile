FROM python:3.14-slim-trixie
WORKDIR /app
RUN groupadd --gid 10001 app && useradd --uid 10001 --gid 10001 --no-create-home app
COPY --chown=10001:10001 discount.py app.py ./
USER 10001:10001
CMD ["python", "app.py"]
