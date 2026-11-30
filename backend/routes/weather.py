from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from pydantic import BaseModel, Field
from backend.database import History, Favourite, get_db
from backend.services.weather_service import fetch_weather
router = APIRouter(prefix='/api')
@router.get('/weather/{city}')
async def weather(city: str, db: Session = Depends(get_db)):
    raw = await fetch_weather(city)
    data = dict(city=raw['name'], temperature=raw['main']['temp'], humidity=raw['main']['humidity'], wind_speed=raw['wind']['speed'], description=raw['weather'][0]['description'])
    db.add(History(**data)); db.commit()
    return data
@router.get('/forecast/{city}')
async def forecast(city: str):
    raw = await fetch_weather(city,'forecast')
    return [{'time':x['dt_txt'], 'temperature':x['main']['temp'], 'description':x['weather'][0]['description']} for x in raw['list']]
@router.get('/history')
def history(db: Session = Depends(get_db)):
    return db.query(History).order_by(History.id.desc()).limit(100).all()
@router.get('/favourites')
def favourites(db: Session = Depends(get_db)):
    return db.query(Favourite).all()
class City(BaseModel):
    city: str = Field(min_length=1,max_length=100)
@router.post('/favourites',status_code=201)
def add_favourite(body: City, db: Session = Depends(get_db)):
    city=body.city.strip()
    if not city: raise HTTPException(422,'City required')
    row=Favourite(city=city); db.add(row)
    try: db.commit()
    except IntegrityError:
        db.rollback(); raise HTTPException(409,'City already saved')
    db.refresh(row); return row
@router.delete('/history/{id}')
def delete_history(id:int, db:Session=Depends(get_db)):
    return remove(History,id,db)
@router.delete('/favourites/{id}')
def delete_favourite(id:int, db:Session=Depends(get_db)):
    return remove(Favourite,id,db)
def remove(model,id,db):
    row=db.get(model,id)
    if not row: raise HTTPException(404,'Record not found')
    db.delete(row); db.commit(); return {'message':'Deleted'}
@router.get('/health')
def health(db:Session=Depends(get_db)):
    db.execute(text('SELECT 1')); return {'backend':'ok','database':'connected'}
