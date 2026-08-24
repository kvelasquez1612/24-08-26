from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

from auth import verify_token


router = APIRouter(
    prefix="/compras",
    tags=["Gestión de Compras"]
)


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)


def obtener_usuario_actual(
    token: str = Depends(oauth2_scheme)
):
    payload = verify_token(token)

    if not payload:
        raise HTTPException(
            status_code=401,
            detail="Token inválido o expirado"
        )

    return payload


@router.get("/protegido")
def endpoint_protegido(
    usuario=Depends(obtener_usuario_actual)
):
    return {
        "mensaje": "Acceso permitido",
        "usuario": usuario
    }