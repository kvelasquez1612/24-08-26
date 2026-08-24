from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from models import Aprendiz
from schemas import (
    AprendizCrear,
    AprendizActualizar,
    AprendizRespuesta
)


router = APIRouter(
    prefix="/aprendices",
    tags=["Gestión de Aprendices"]
)


@router.get(
    "/",
    response_model=List[AprendizRespuesta]
)
def obtener_aprendices(
    db: Session = Depends(get_db)
):
    return db.query(Aprendiz).all()


@router.get(
    "/{aprendiz_id}",
    response_model=AprendizRespuesta
)
def obtener_aprendiz(
    aprendiz_id: int,
    db: Session = Depends(get_db)
):
    aprendiz = db.query(Aprendiz).filter(
        Aprendiz.id == aprendiz_id
    ).first()

    if not aprendiz:
        raise HTTPException(
            status_code=404,
            detail="Aprendiz no encontrado"
        )

    return aprendiz


@router.post(
    "/",
    response_model=AprendizRespuesta
)
def crear_aprendiz(
    aprendiz: AprendizCrear,
    db: Session = Depends(get_db)
):
    correo_existente = db.query(Aprendiz).filter(
        Aprendiz.correo == aprendiz.correo
    ).first()

    if correo_existente:
        raise HTTPException(
            status_code=400,
            detail="El correo ya está registrado"
        )

    nuevo_aprendiz = Aprendiz(
        nombre=aprendiz.nombre,
        apellido=aprendiz.apellido,
        correo=aprendiz.correo,
        ficha=aprendiz.ficha
    )

    db.add(nuevo_aprendiz)
    db.commit()
    db.refresh(nuevo_aprendiz)

    return nuevo_aprendiz


@router.put(
    "/{aprendiz_id}",
    response_model=AprendizRespuesta
)
def actualizar_aprendiz(
    aprendiz_id: int,
    datos: AprendizCrear,
    db: Session = Depends(get_db)
):
    aprendiz = db.query(Aprendiz).filter(
        Aprendiz.id == aprendiz_id
    ).first()

    if not aprendiz:
        raise HTTPException(
            status_code=404,
            detail="Aprendiz no encontrado"
        )

    aprendiz.nombre = datos.nombre
    aprendiz.apellido = datos.apellido
    aprendiz.correo = datos.correo
    aprendiz.ficha = datos.ficha

    db.commit()
    db.refresh(aprendiz)

    return aprendiz


@router.patch(
    "/{aprendiz_id}",
    response_model=AprendizRespuesta
)
def actualizar_parcial_aprendiz(
    aprendiz_id: int,
    datos: AprendizActualizar,
    db: Session = Depends(get_db)
):
    aprendiz = db.query(Aprendiz).filter(
        Aprendiz.id == aprendiz_id
    ).first()

    if not aprendiz:
        raise HTTPException(
            status_code=404,
            detail="Aprendiz no encontrado"
        )

    datos_actualizados = datos.model_dump(
        exclude_unset=True
    )

    for campo, valor in datos_actualizados.items():
        setattr(aprendiz, campo, valor)

    db.commit()
    db.refresh(aprendiz)

    return aprendiz


@router.delete(
    "/{aprendiz_id}"
)
def eliminar_aprendiz(
    aprendiz_id: int,
    db: Session = Depends(get_db)
):
    aprendiz = db.query(Aprendiz).filter(
        Aprendiz.id == aprendiz_id
    ).first()

    if not aprendiz:
        raise HTTPException(
            status_code=404,
            detail="Aprendiz no encontrado"
        )

    db.delete(aprendiz)
    db.commit()

    return {
        "mensaje": "Aprendiz eliminado correctamente"
    }