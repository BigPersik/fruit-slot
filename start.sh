#!/bin/bash
# Запуск Fruit Slot на сервері (production)
cd "$(dirname "$0")"
PORT="${PORT:-5000}"
exec gunicorn --bind "0.0.0.0:${PORT}" --workers 1 --threads 4 app:app
