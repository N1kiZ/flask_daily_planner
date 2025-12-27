
# Flask Daily Planner

Простейшее веб-приложение (Flask) — ежедневник.

## Возможности
- Форма ввода данных (текст + выпадающий список)
- Просмотр списка записей
- Редактирование и удаление записей

## Запуск
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install flask
python app.py
```

Открыть в браузере: http://127.0.0.1:5000/

## Загрузка в GitHub
```bash
git init
git add .
git commit -m "Initial commit: Flask daily planner"
git branch dev
git checkout dev
git commit --allow-empty -m "Dev branch created"
git checkout main
git remote add origin https://github.com/USERNAME/REPO.git
git push -u origin main
git push origin dev
```

Для демонстрации показать:
- работу приложения
- репозиторий
- историю коммитов
- наличие веток
