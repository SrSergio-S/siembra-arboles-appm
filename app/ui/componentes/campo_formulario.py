"""Campo de formulario con etiqueta, control y mensaje de error."""

from typing import Any, Mapping, Optional, Sequence, Tuple

from app.ui.dom import Dom

Opcion = Tuple[str, str]  # (valor, texto visible)


class CampoFormulario:
    """Agrupa los elementos de un campo y expone su valor y su error.

    Se construye con los métodos de clase :meth:`entrada`, :meth:`seleccion`
    y :meth:`area_texto` según el tipo de control.
    """

    PREFIJO_ID = "campo-"

    def __init__(self, dom: Dom, nombre: str, etiqueta: str, control: Any, columnas: int) -> None:
        self.nombre = nombre
        self._control = control
        self._contenedor = dom.crear("div", f"campo ocupa-{columnas}")
        self._mensaje_error = dom.crear("small", "campo-error", atributos={"aria-live": "polite"})
        control.setAttribute("id", self.PREFIJO_ID + nombre)
        control.setAttribute("name", nombre)
        dom.agregar(
            self._contenedor,
            dom.crear("label", texto=etiqueta, atributos={"for": self.PREFIJO_ID + nombre}),
            control,
            self._mensaje_error,
        )

    # --- Constructores alternativos -----------------------------------------
    @classmethod
    def entrada(
        cls,
        dom: Dom,
        nombre: str,
        etiqueta: str,
        columnas: int,
        atributos: Optional[Mapping[str, str]] = None,
    ) -> "CampoFormulario":
        """Campo ``<input>``; el tipo se indica en ``atributos``."""
        return cls(dom, nombre, etiqueta, dom.crear("input", atributos=atributos), columnas)

    @classmethod
    def seleccion(
        cls,
        dom: Dom,
        nombre: str,
        etiqueta: str,
        columnas: int,
        opciones: Sequence[Opcion],
        valor_inicial: str = "",
    ) -> "CampoFormulario":
        """Campo ``<select>`` con las opciones indicadas."""
        control = dom.crear("select")
        for valor, texto in opciones:
            dom.agregar(control, dom.crear("option", texto=texto, atributos={"value": valor}))
        control.value = valor_inicial
        return cls(dom, nombre, etiqueta, control, columnas)

    @classmethod
    def area_texto(
        cls,
        dom: Dom,
        nombre: str,
        etiqueta: str,
        columnas: int,
        atributos: Optional[Mapping[str, str]] = None,
    ) -> "CampoFormulario":
        """Campo ``<textarea>`` de varias líneas."""
        return cls(dom, nombre, etiqueta, dom.crear("textarea", atributos=atributos), columnas)

    # --- API pública ---------------------------------------------------------
    @property
    def elemento(self) -> Any:
        """Contenedor HTML del campo, listo para insertarse en el formulario."""
        return self._contenedor

    @property
    def valor(self) -> str:
        """Valor actual del control como texto."""
        return str(self._control.value)

    def mostrar_error(self, mensaje: str) -> None:
        self._mensaje_error.textContent = mensaje
        self._contenedor.classList.add("con-error")
        self._control.setAttribute("aria-invalid", "true")

    def limpiar_error(self) -> None:
        self._mensaje_error.textContent = ""
        self._contenedor.classList.remove("con-error")
        self._control.removeAttribute("aria-invalid")
