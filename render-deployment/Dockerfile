FROM nginx:alpine

RUN apk add --no-cache python3

WORKDIR /app

COPY services/web/static/ /app/services/web/static/
COPY services/git-server/www/ /app/services/git-server/www/
COPY services/artifact-server/www/ /app/services/artifact-server/www/
COPY render-deployment/artifact-index.html /app/services/artifact-server/www/index.html
COPY services/api/www/ /app/services/api/www/

RUN mkdir -p /app/vault
COPY services/vault-api/app/server.py /app/vault/server.py

COPY render-deployment/nginx/default.conf /etc/nginx/conf.d/default.conf
COPY render-deployment/start.sh /app/start.sh

ENV PYTHONUNBUFFERED=1

EXPOSE 10000

CMD ["sh", "/app/start.sh"]
