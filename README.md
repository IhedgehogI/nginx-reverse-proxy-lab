# Лабораторная работа 16
# Nginx Reverse Proxy, HTTP, Python Sockets и Flask

Проект повторяет учебный стенд, где студент сначала работает со статическим
сайтом и протоколом HTTP, затем пишет Python socket client/server и публикует
`Flask` через `Nginx reverse proxy`.

---

## Содержание

- 1. Цель работы
- 2. Итоговый результат
- 3. Архитектура стенда
- 4. Требования к среде
- 5. Структура проекта
- 6. Порядок запуска
- 7. Контрольная проверка
- 8. Адреса доступа
- 9. Что показывать на защите
- 10. Типовые ошибки
- 11. Вопросы для защиты
- 12. Исходная лабораторная

---

## 1. Цель работы

После выполнения работы студент должен уметь:

- понимать разницу между static site и reverse proxy;
- вручную анализировать HTTP-запросы и ответы;
- создавать учебный HTTP client на Python sockets;
- создавать учебный HTTP server на Python sockets;
- публиковать Flask backend через `Nginx`;
- настраивать `HTTPS` и redirect `HTTP -> HTTPS`.

Главная идея: пройти путь от низкоуровневого HTTP и сокетов до полноценной
схемы `Nginx -> Flask`.

---

## 2. Итоговый результат

После запуска должны работать:

- `site1.local` -> статический сайт через `Nginx`;
- `flask.local` -> Flask backend через reverse proxy;
- `127.0.0.1:18281` -> Python socket web server;
- `HTTPS` для `site1.local`;
- redirect с `HTTP` на `HTTPS`.

---

## 3. Архитектура стенда

```mermaid
flowchart LR
    Client[Browser or curl] --> Nginx[Nginx :18200 / :18243]
    Nginx -->|static site1.local| Static[Static HTML]
    Nginx -->|proxy_pass flask.local| Flask[Flask + Gunicorn :5000]
    Client --> SocketServer[Python socket server :18281]
```

В этом проекте объединены две линии:

- промышленный путь через `Nginx`;
- учебный путь через raw sockets.

---

## 4. Требования к среде

Используются:

- Linux-хост;
- `Docker`;
- `Docker Compose`;
- локальные доменные записи или `curl --resolve`.

Хостовые порты в этой адаптации:

- `18200` -> HTTP
- `18243` -> HTTPS
- `18281` -> Python socket server

---

## 5. Структура проекта

```text
flask/
nginx/
socket-server/
socket-client/
systemd/
verify.sh
up.sh
status.sh
down.sh
```

Назначение:

- `flask/` -> backend-приложение;
- `nginx/` -> static site, proxy и TLS-конфигурация;
- `socket-server/` -> учебный web server;
- `socket-client/` -> учебные HTTP clients;
- `systemd/` -> пример service unit;
- `verify.sh` -> интеграционная проверка.

---

## 6. Порядок запуска

### Шаг 1. Запуск проекта

```bash
./up.sh
```

### Шаг 2. Просмотр состояния

```bash
./status.sh
```

### Шаг 3. Проверка

```bash
./verify.sh
```

### Шаг 4. Остановка

```bash
./down.sh
```

Дополнительно можно вручную проверить socket client:

```bash
python3 socket-client/client_basic.py 127.0.0.1 18281 /
python3 socket-client/client_split.py 127.0.0.1 18281 /docs/guide.html
```

---

## 7. Контрольная проверка

Команда:

```bash
./verify.sh
```

Проверяется:

- redirect `site1.local` с `HTTP` на `HTTPS`;
- HTTPS-страница `site1.local`;
- JSON endpoint у `flask.local`;
- POST echo endpoint у Flask;
- работа Python socket server;
- корректная работа двух socket clients.

Ожидаемый результат:

```text
verify=ok project=02-nginx-reverse-proxy http=18200 https=18243 socket=18281
```

---

## 8. Адреса доступа

- `http://site1.local:18200/`
- `https://site1.local:18243/`
- `http://flask.local:18200/`
- `http://127.0.0.1:18281/`

---

## Быстрый запуск на другом ПК

Минимальный путь:

1. Установить `git`, `docker`, `docker compose`.
2. Склонировать репозиторий.
3. При необходимости добавить локальные доменные записи.
4. Выполнить:

```bash
./up.sh
./verify.sh
```

После этого будут доступны `site1.local`, `flask.local` и Python socket server.

---

## 9. Что показывать на защите

Полезный набор доказательств:

- вывод `./status.sh`;
- браузерная страница `site1.local`;
- браузерная или `curl`-проверка `flask.local/api/status`;
- пример ручного socket client запроса;
- успешный `./verify.sh`.

---

## 10. Типовые ошибки

### `502 Bad Gateway`

Обычно означает, что Flask backend не поднялся или недоступен из `Nginx`.

### Не работает redirect

Проверьте конфигурацию `site1.local.conf` и правильность порта `18243`.

### Не работает socket server

Проверьте:

- что контейнер healthy;
- что путь к файлам корректный;
- что запрос не уходит на запрещённый ресурс.

---

## 11. Вопросы для защиты

- Что делает `proxy_pass`?
- Почему `Host` важен для virtual hosts?
- Чем отличается static site от backend behind proxy?
- Для чего нужен `301 redirect`?
- Почему в учебной части полезно писать собственный socket server?

---

## 12. Исходная лабораторная

- `https://github.com/Mohanad0101/L16_NGINX_Reverse_Proxy`
