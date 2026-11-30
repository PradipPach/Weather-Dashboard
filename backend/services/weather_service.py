import os
import httpx
from fastapi import HTTPException
from dotenv import load_dotenv
load_dotenv()
async def fetch_weather(city, endpoint='weather'):
    key = os.getenv('WEATHER_API_KEY')
    if not key or key == 'your_openweathermap_key':
        raise HTTPException(503, 'Configure WEATHER_API_KEY in .env')
    try:
        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.get('https://api.openweathermap.org/data/2.5/'+endpoint, params={'q':city,'appid':key,'units':'metric'})
        if response.status_code == 404:
            raise HTTPException(404,'City not found')
        if response.status_code == 429:
            raise HTTPException(503,'Weather API rate limit reached')
        response.raise_for_status()
        return response.json()
    except (httpx.HTTPError, ValueError):
        raise HTTPException(502,'Weather provider request failed; check API key and connection')
