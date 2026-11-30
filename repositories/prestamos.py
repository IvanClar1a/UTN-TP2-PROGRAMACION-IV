from collections.abc import Sequence
from typing import Annotated

from fastapi import Depends
from sqlmodel import col, select

from database import SessionDep
from models.libro import Libro
from models.prestamo import Prestamo


class PrestamoRepository:
    def __init__(self, session: SessionDep):
        self.session = session

    def get_by_id(self, prestamo_id: int) -> Prestamo | None:
        return self.session.get(Prestamo, prestamo_id)

    def get_by_socio(
        self, socio_id: int, activos: bool | None = None
    ) -> Sequence[Prestamo]:
        statement = select(Prestamo).where(col(Prestamo.socio_id) == socio_id)
        if activos is True:
            statement = statement.where(col(Prestamo.fecha_devolucion).is_(None))
        elif activos is False:
            statement = statement.where(
                col(Prestamo.fecha_devolucion).is_not(None)
            )
        return self.session.exec(statement).all()

    def save_with_libro(self, prestamo: Prestamo, libro: Libro) -> Prestamo:
        self.session.add(libro)
        self.session.add(prestamo)
        self.session.commit()
        self.session.refresh(prestamo)
        return prestamo


PrestamoRepositoryDep = Annotated[
    PrestamoRepository, Depends(PrestamoRepository)
]