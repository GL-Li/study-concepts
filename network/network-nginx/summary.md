## nginx.html

### reverse proxy

A serve in `/etc/nginx/conf.d/proxy.conf` -- how to understand this reverse proxy:
- When a request to `http//example.com/api/users` at port 80 comes in, it matches `location /api/` and the request is forwarded to `http://127.0.0.1:3000/api/users`.
- Line `proxy_pass xxxx` makes a reverse proxy

**Header normalization**: pass client's http request headers to the app at local address. Otherwise, the nginx proxy's header, whatever they are, are passed to the app. A common normalization is:
- `proxy_set_header Host              $host;`: 
- `proxy_set_header X-Real-IP         $remote_addr;`
- `proxy_set_header X-Forwarded-For   $proxy_add_x_Forwarded_for;`
- `proxy_set_header X-Forwarded-Proto $scheme;`

```
server {
    listen 80;
    server_name example.com;

    location /api/ {
        proxy_pass http://127.0.0.1:3000;
        proxy_set_header Host              $host;
        proxy_set_header X-Real-IP         $remote_addr;
        proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    location /static/ { ... }
}
```
