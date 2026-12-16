"""Validación de los datos de entrada de una nueva siembra."""

from datetime import date
from typing import Callable, Dict, Mapping, Optional

from app.configuracion import ajustes
from app.datos.catalogo_especies import CatalogoEspecies
from app.modelos.estado_siembra import EstadoSiembra
from app.servicios.datos_siembra import DatosSiembra
from app.servicios.errores import ErrorValidacion


class ValidadorSiembra:
    """Convierte los textos de un formulario en :class:`DatosSiembra`.

    Cada campo se valida en su propio método privado; todos los errores se
    acumulan para que el usuario pueda corregirlos de una sola vez.
    """

    def __init__(
        self,
        catalogo: CatalogoEspecies,
        obtener_hoy: Callable[[], date] = date.today,
    ) -> None:
        self._catalogo = catalogo
        # Se inyecta la fuente de la fecha actual para poder probar los
        # casos límite sin depender del reloj del sistema.
        self._obtener_hoy = obtener_hoy

    def validar(self, entrada: Mapping[str, str]) -> DatosSiembra:
        """Valida la entrada completa.

        Raises:
            ErrorValidacion: si uno o más campos son inválidos.
        """
        errores: Dict[str, str] = {}

        codigo_especie = self._validar_especie(entrada.get("especie", ""), errores)
        cantidad = self._validar_cantidad(entrada.get("cantidad", ""), errores)
        ubicacion = self._validar_texto(
            "ubicacion", entrada.get("ubicacion", ""), ajustes.LONGITUD_MAXIMA_UBICACION, errores
        )
        responsable = self._validar_texto(
            "responsable", entrada.get("responsable", ""), ajustes.LONGITUD_MAXIMA_RESPONSABLE, errores
        )
        estado = self._validar_estado(entrada.get("estado", ""), errores)
        fecha = self._validar_fecha(entrada.get("fecha", ""), estado, errores)
        notas = self._validar_notas(entrada.get("notas", ""), errores)

        if errores:
            raise ErrorValidacion(errores)

        # Tras comprobar que no hay errores, todos los valores existen.
        return DatosSiembra(
            codigo_especie=codigo_especie,
            cantidad=cantidad,  # type: ignore[arg-type]
            ubicacion=ubicacion,
            responsable=responsable,
            fecha=fecha,  # type: ignore[arg-type]
            estado=estado,  # type: ignore[arg-type]
            notas=notas,
        )

    # --- Validaciones por campo --------------------------------------------
    def _validar_especie(self, valor: str, errores: Dict[str, str]) -> str:
        codigo = valor.strip()
        if not self._catalogo.existe(codigo):
            errores["especie"] = "Selecciona una especie del catálogo."
        return codigo

    @staticmethod
    def _validar_cantidad(valor: str, errores: Dict[str, str]) -> Optional[int]:
        try:
            cantidad = int(str(valor).strip())
        except ValueError:
            errores["cantidad"] = "La cantidad debe ser un número entero."
            return None
        if not ajustes.CANTIDAD_MINIMA <= cantidad <= ajustes.CANTIDAD_MAXIMA:
            errores["cantidad"] = f"La cantidad debe estar entre {ajustes.CANTIDAD_MINIMA} y {ajustes.CANTIDAD_MAXIMA}."
            return None
        return cantidad

    @staticmethod
    def _validar_texto(campo: str, valor: str, longitud_maxima: int, errores: Dict[str, str]) -> str:
        texto = " ".join(valor.split())  # Normaliza espacios repetidos.
        if not ajustes.LONGITUD_MINIMA_TEXTO <= len(texto) <= longitud_maxima:
            errores[campo] = f"Debe tener entre {ajustes.LONGITUD_MINIMA_TEXTO} y {longitud_maxima} caracteres."
        return texto

    @staticmethod
    def _validar_estado(valor: str, errores: Dict[str, str]) -> Optional[EstadoSiembra]:
        try:
            estado = EstadoSiembra.desde_valor(valor.strip())
        except ValueError:
            errores["estado"] = "Selecciona un estado válido."
            return None
        if not estado.es_activa:
            errores["estado"] = "Una siembra nueva no puede registrarse como perdida."
            return None
        return estado

    def _validar_fecha(self, valor: str, estado: Optional[EstadoSiembra], errores: Dict[str, str]) -> Optional[date]:
        try:
            fecha = date.fromisoformat(valor.strip())
        except ValueError:
            errores["fecha"] = "Indica una fecha válida."
            return None
        # Solo las siembras planificadas pueden tener fecha futura.
        if estado is not EstadoSiembra.PLANIFICADA and fecha > self._obtener_hoy():
            errores["fecha"] = "Una siembra realizada no puede tener fecha futura."
            return None
        return fecha

    @staticmethod
    def _validar_notas(valor: str, errores: Dict[str, str]) -> str:
        notas = valor.strip()
        if len(notas) > ajustes.LONGITUD_MAXIMA_NOTAS:
            errores["notas"] = f"Máximo {ajustes.LONGITUD_MAXIMA_NOTAS} caracteres."
        return notas
