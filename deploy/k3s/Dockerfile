FROM nginxinc/nginx-unprivileged:1.27-alpine
RUN sed -i 's/worker_processes  auto;/worker_processes  1;/' /etc/nginx/nginx.conf
COPY deploy/k3s/nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html manifest.webmanifest sw.js /usr/share/nginx/html/
COPY icons/ /usr/share/nginx/html/icons/
COPY .well-known/ /usr/share/nginx/html/.well-known/
