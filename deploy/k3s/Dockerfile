FROM nginxinc/nginx-unprivileged:1.27-alpine
COPY index.html manifest.webmanifest sw.js /usr/share/nginx/html/
COPY icons/ /usr/share/nginx/html/icons/
COPY .well-known/ /usr/share/nginx/html/.well-known/
