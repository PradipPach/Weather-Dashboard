# Weather Dashboard
FastAPI + OpenWeatherMap + MySQL + HTML/CSS/JS. Local single-user demo, no authentication.

## Windows PowerShell setup
1. Install Python 3.10+ and MySQL Server; start MySQL.
2. In MySQL Workbench or MySQL shell run `CREATE DATABASE IF NOT EXISTS weather_db;`.
3. Open the extracted weather-project folder in VS Code terminal.
4. Run `python -m venv .venv`, then `.\.venv\Scripts\Activate.ps1`, then `pip install -r requirements.txt`.
5. Run `Copy-Item .env.example .env`. Edit .env with your MySQL credentials and OpenWeatherMap API key (https://openweathermap.org/api). Never commit .env.
6. Run `python -m uvicorn backend.main:app --reload`.
7. Open http://127.0.0.1:8000/ for frontend and http://127.0.0.1:8000/docs for Swagger. Tables are created automatically on startup.

## Test
GET /api/health; GET /api/weather/Pune; GET /api/forecast/Pune; GET /api/history; POST /api/favourites with {"city":"Pune"}; GET /api/favourites; DELETE /api/favourites/{id}; DELETE /api/history/{id}.
In MySQL: USE weather_db; SHOW TABLES; SELECT * FROM weather_history; SELECT * FROM favourite_cities;

Frontend fetch -> FastAPI -> httpx -> OpenWeatherMap -> JSON -> MySQL history -> frontend. Forecast is displayed at 3-hour intervals. Wind speed is m/s. A weather search writes a history record even though it uses GET (local demo). No real API key is bundled. Live integration requires your credentials and internet access.
