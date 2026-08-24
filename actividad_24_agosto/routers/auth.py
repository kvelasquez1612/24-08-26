from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Usuario
from schemas import UsuarioRegistro, UsuarioLogin
from auth import hash_password, verify_password, create_access_token


router = APIRouter(
    prefix="/auth",
    tags=["Autenticación"]
)


@router.post("/registro")
def registro(
    usuario: UsuarioRegistro,
    db: Session = Depends(get_db)
):
    usuario_existente = db.query(Usuario).filter(
        Usuario.correo == usuario.correo
    ).first()

    if usuario_existente:
        raise HTTPException(
            status_code=400,
            detail="El usuario ya está registrado"
        )

    nuevo_usuario = Usuario(
        nombre=usuario.nombre,
        correo=usuario.correo,
        password=hash_password(usuario.password)
    )

    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)

    return {
        "mensaje": "Usuario registrado correctamente"
    }


@router.post("/login")
def login(
    usuario: UsuarioLogin,
    db: Session = Depends(get_db)
):
    usuario_db = db.query(Usuario).filter(
        Usuario.correo == usuario.correo
    ).first()

    if not usuario_db:
        raise HTTPException(
            status_code=401,
            detail="Correo o contraseña incorrectos"
        )

    if not verify_password(
        usuario.password,
        usuario_db.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Correo o contraseña incorrectos"
        )

    token = create_access_token(
        data={
            "sub": usuario_db.correo
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }