#!/bin/sh

echo "Waiting for SQL Server..."

sleep 30

echo "Applying migrations..."

python manage.py migrate

echo "Starting Django..."

python manage.py runserver 0.0.0.0:8000