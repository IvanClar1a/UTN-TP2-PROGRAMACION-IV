from repositories.autores import AutorRepository, AutorRepositoryDep
from repositories.libros import LibroRepository, LibroRepositoryDep
from repositories.prestamos import PrestamoRepository, PrestamoRepositoryDep
from repositories.socios import SocioRepository, SocioRepositoryDep

__all__ = [
    "AutorRepository",
    "AutorRepositoryDep",
    "LibroRepository",
    "LibroRepositoryDep",
    "SocioRepository",
    "SocioRepositoryDep",
    "PrestamoRepository",
    "PrestamoRepositoryDep",
]