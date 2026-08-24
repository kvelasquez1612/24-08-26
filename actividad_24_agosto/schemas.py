from pydantic import BaseModel, EmailStr
from typing import Optional


class UsuarioRegistro(BaseModel):
    nombre: str
    correo: EmailStr
    password: str


class UsuarioLogin(BaseModel):
    correo: EmailStr
    password: str


class AprendizCrear(BaseModel):
    nombre: str
    apellido: str
    correo: EmailStr
    ficha: str


class AprendizActualizar(BaseModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    correo: Optional[EmailStr] = None
    ficha: Optional[str] = None


class AprendizRespuesta(BaseModel):
    id: int
    nombre: str
    apellido: str
    correo: EmailStr
    ficha: str

    class Config:
        from_attributes = True