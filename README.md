# EGE Score Service

EGE Score Service – сервис для учёта и просмотра баллов ЕГЭ через Telegram-бота.

## Запуск
```bash
docker-compose up --build
```

#### Не забудьте ввести свой BOT_TOKEN в bot/.env


## Контейнеры

- **db** – PostgreSQL  
- **api** – FastAPI  
- **bot** – Telegram-бот  

API-документация доступна на [http://localhost:8000/docs](http://localhost:8000/docs)


## Бот команды

- **/start** – приветствие  
- **/register** – регистрация  
- **/enter_scores** – ввод баллов  
- **/view_scores** – просмотр баллов  

## API

- **POST /students/** – регистрация  
- **POST /scores/** – добавление/обновление балла  
- **GET /scores/{telegram_id}** – получение всех баллов  
 
