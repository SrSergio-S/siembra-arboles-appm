"""Formulario de registro de una nueva siembra."""

from datetime import date
from typing import Any, Callable, Dict, List, Mapping

from app.configuracion import ajustes
from app.datos.catalogo_especies import CatalogoEspecies
from app.modelos.estado_siembra import EstadoSiembra
from app.ui.componentes.campo_formulario import CampoFormulario, Opcion
from app.ui.dom import Dom
from app.ui.gestor_eventos import GestorEventos


class FormularioSiembra:
    """Construye el formulario, lee sus valores y muestra errores.

    No conoce las reglas de negocio: solo entrega un diccionario de textos
    al callback ``al_enviar`` y pinta los errores que le indiquen.
    """

    def __init__(
        self,
        dom: Dom,
        gestor: GestorEventos,
        catalogo: CatalogoEspecies,
        hoy: date,
        al_enviar: Callable[[Dict[str, str]], None],
        al_cancelar: Callable[[], None],
    ) -> None:
        self._dom = dom
        self._gestor = gestor
        self._catalogo = catalogo
        self._hoy = hoy
        self._al_enviar = al_enviar
        self._al_cancelar = al_cancelar
        self._campos: List[CampoFormulario] = []

    def renderizar(self) -> Any:
        """Devuelve el ``<form>`` completo con su rejilla de tres columnas."""
        formulario = self._dom.crear("form", "formulario rejilla ocupa-3", atributos={"novalidate": ""})
        self._campos = self._crear_campos()
        for campo in self._campos:
            self._dom.agregar(formulario, campo.elemento)
        self._dom.agregar(formulario, *self._crear_botones())
        self._gestor.escuchar(formulario, "submit", self._manejar_envio)
        return formulario

    def mostrar_errores(self, errores: Mapping[str, str]) -> None:
        """Pinta cada error junto a su campo y limpia los demás."""
        for campo in self._campos:
            if campo.nombre in errores:
                campo.mostrar_error(errores[campo.nombre])
            else:
                campo.limpiar_error()

    # --- Construcción -------------------------------------------------------
    def _crear_campos(self) -> List[CampoFormulario]:
        dom = self._dom
        return [
            CampoFormulario.seleccion(dom, "especie", "Especie", 3, self._opciones_especies()),
            # Fila de tres columnas: cantidad | fecha | estado.
            CampoFormulario.entrada(
                dom,
                "cantidad",
                "Cantidad",
                1,
                {
                    "type": "number",
                    "inputmode": "numeric",
                    "min": str(ajustes.CANTIDAD_MINIMA),
                    "max": str(ajustes.CANTIDAD_MAXIMA),
                    "value": "1",
                },
            ),
            CampoFormulario.entrada(dom, "fecha", "Fecha", 1, {"type": "date", "value": self._hoy.isoformat()}),
            CampoFormulario.seleccion(
                dom, "estado", "Estado", 1, self._opciones_estado(), EstadoSiembra.SEMBRADA.value
            ),
            CampoFormulario.entrada(
                dom,
                "ubicacion",
                "Ubicación",
                3,
                {
                    "type": "text",
                    "placeholder": "Ej.: Parque La Floresta, sector norte",
                    "maxlength": str(ajustes.LONGITUD_MAXIMA_UBICACION),
                    "autocomplete": "off",
                },
            ),
            CampoFormulario.entrada(
                dom,
                "responsable",
                "Responsable",
                3,
                {
                    "type": "text",
                    "placeholder": "Nombre de la persona o grupo",
                    "maxlength": str(ajustes.LONGITUD_MAXIMA_RESPONSABLE),
                    "autocomplete": "name",
                },
            ),
            CampoFormulario.area_texto(
                dom,
                "notas",
                "Notas (opcional)",
                3,
                {"rows": "3", "maxlength": str(ajustes.LONGITUD_MAXIMA_NOTAS)},
            ),
        ]

    def _crear_botones(self) -> List[Any]:
        cancelar = self._dom.crear("button", "boton secundario ocupa-1", "Cancelar", {"type": "button"})
        guardar = self._dom.crear("button", "boton primario ocupa-2", "🌱 Guardar siembra", {"type": "submit"})
        self._gestor.escuchar(cancelar, "click", lambda _evento: self._al_cancelar())
        return [cancelar, guardar]

    def _opciones_especies(self) -> List[Opcion]:
        opciones: List[Opcion] = [("", "Selecciona una especie…")]
        opciones.extend(
            (especie.codigo, f"{especie.icono} {especie.nombre_comun}") for especie in self._catalogo.listar()
        )
        return opciones

    @staticmethod
    def _opciones_estado() -> List[Opcion]:
        return [(estado.value, estado.etiqueta) for estado in EstadoSiembra if estado.es_activa]

    # --- Eventos ------------------------------------------------------------
    def _manejar_envio(self, evento: Any) -> None:
        evento.preventDefault()
        self._al_enviar({campo.nombre: campo.valor for campo in self._campos})
