# L16 NGINX Reverse Proxy

Source lab:
- `https://github.com/Mohanad0101/L16_NGINX_Reverse_Proxy`

This isolated project implements the final lab state without touching the host
port `80`.

## Host Ports

- `18200` -> Nginx HTTP
- `18243` -> Nginx HTTPS for `site1.local`
- `18281` -> Python socket web server

## Covered Lab Parts

- Nginx virtual host for `site1.local`
- HTTPS and `301` redirect for `site1.local`
- Flask app for `flask.local` behind Nginx reverse proxy
- Python socket server with static files, MIME handling and `404`
- Python socket clients with raw HTTP requests

## Commands

```bash
./up.sh
./status.sh
./verify.sh
./down.sh
```

## Browser Targets

- `http://site1.local:18200/`
- `https://site1.local:18243/`
- `http://flask.local:18200/`
- `http://127.0.0.1:18281/`
