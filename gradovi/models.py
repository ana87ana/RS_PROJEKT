from pydantic import BaseModel

class NoviGrad(BaseModel): 
    naziv: str
    
class Grad(NoviGrad):
    id: int
    
    model_config = { "from_attributes": True }
        