FROM nginx:1.27-alpine

RUN apk add --no-cache openssl
RUN mkdir -p /etc/nginx/ssl && \
    openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
      -keyout /etc/nginx/ssl/site1.local.key \
      -out /etc/nginx/ssl/site1.local.crt \
      -subj "/CN=site1.local"

COPY conf.d/ /etc/nginx/conf.d/
COPY html/ /usr/share/nginx/html/

