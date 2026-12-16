"""Casos de uso de la aplicación sobre las siembras."""

import uuid
from typing import Callable, Dict, List, Mapping

from app.modelos.estado_siembra import EstadoSiembra
from app.modelos.resumen_impacto import ResumenImpacto
from app.modelos.siembra import Siembra
from app.repositorios.repositorio_base import RepositorioSiembras
from app.servicios.calculadora_impacto import CalculadoraImpacto
from app.servicios.errores import ErrorDominio, SiembraNoEncontrada
from app.servicios.validador_siembra import ValidadorSiembra


def _generar_identificador() -> str:
    """Genera un identificador corto y suficientemente único."""
    return uuid.uuid4().hex[:12]


class ServicioSiembras:
    """Fachada que coordina validación, persistencia y cálculos.

    La interfaz gráfica solo habla con este servicio, de modo que las reglas
    de negocio no quedan mezcladas con el código de presentación.
    """

    def __init__(
        self,
        repositorio: RepositorioSiembras,
        validador: ValidadorSiembra,
        calculadora: CalculadoraImpacto,
        generar_identificador: Callable[[], str] = _generar_identificador,
    ) -> None:
        self._repositorio = repositorio
        self._validador = validador
        self._calculadora = calculadora
        self._generar_identificador = generar_identificador

    # --- Consultas ----------------------------------------------------------
    def listar(self) -> List[Siembra]:
        """Siembras ordenadas de la más reciente a la más antigua."""
        return sorted(
            self._repositorio.listar(),
            key=lambda siembra: (siembra.fecha, siembra.identificador),
            reverse=True,
        )

    def ultimas(self, cantidad: int) -> List[Siembra]:
        """Las ``cantidad`` siembras más recientes."""
        return self.listar()[:cantidad]

    def resumen(self) -> ResumenImpacto:
        """Métricas de impacto de todas las siembras activas."""
        return self._calculadora.calcular(self._repositorio.listar())

    def arboles_por_especie(self) -> Dict[str, int]:
        """Árboles activos agrupados por especie."""
        return self._calculadora.arboles_por_especie(self._repositorio.listar())

    # --- Comandos -----------------------------------------------------------
    def registrar(self, entrada: Mapping[str, str]) -> Siembra:
        """Valida y guarda una nueva siembra.

        Raises:
            ErrorValidacion: si los datos no son válidos.
        """
        datos = self._validador.validar(entrada)
        siembra = Siembra(
            identificador=self._generar_identificador(),
            codigo_especie=datos.codigo_especie,
            cantidad=datos.cantidad,
            ubicacion=datos.ubicacion,
            responsable=datos.responsable,
            fecha=datos.fecha,
            estado=datos.estado,
            notas=datos.notas,
        )
        self._repositorio.guardar(siembra)
        return siembra

    def avanzar_estado(self, identificador: str) -> Siembra:
        """Pasa la siembra a la siguiente etapa de su ciclo de vida.

        Raises:
            SiembraNoEncontrada: si no existe.
            ErrorDominio: si la siembra ya está en un estado final.
        """
        siembra = self._obtener_o_fallar(identificador)
        siguiente = siembra.estado.siguiente()
        if siguiente is None:
            raise ErrorDominio("Esta siembra ya no puede avanzar de estado.")
        actualizada = siembra.con_estado(siguiente)
        self._repositorio.guardar(actualizada)
        return actualizada

    def marcar_perdida(self, identificador: str) -> Siembra:
        """Marca una siembra activa como perdida.

        Raises:
            SiembraNoEncontrada: si no existe.
            ErrorDominio: si ya estaba marcada como perdida.
        """
        siembra = self._obtener_o_fallar(identificador)
        if not siembra.es_activa:
            raise ErrorDominio("Esta siembra ya está marcada como perdida.")
        actualizada = siembra.con_estado(EstadoSiembra.PERDIDA)
        self._repositorio.guardar(actualizada)
        return actualizada

    def eliminar(self, identificador: str) -> None:
        """Elimina definitivamente una siembra.

        Raises:
            SiembraNoEncontrada: si no existe.
        """
        if not self._repositorio.eliminar(identificador):
            raise SiembraNoEncontrada(identificador)

    # --- Métodos privados ---------------------------------------------------
    def _obtener_o_fallar(self, identificador: str) -> Siembra:
        siembra = self._repositorio.obtener(identificador)
        if siembra is None:
            raise SiembraNoEncontrada(identificador)
        return siembra
