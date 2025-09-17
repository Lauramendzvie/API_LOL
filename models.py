from pydantic import BaseModel

class PersonagensLeagueOfLegends(BaseModel):
    nome: str
    estilo: str
    foto: str  
