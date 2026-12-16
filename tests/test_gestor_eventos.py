"""Pruebas de la liberación de eventos y temporizadores."""

from app.ui.gestor_eventos import GestorEventos
from app.ui.temporizador import Temporizador


class ProxyFalso:
    def __init__(self, funcion) -> None:
        self.funcion = funcion
        self.destruido = False

    def __call__(self, *args):
        return self.funcion(*args)

    def destroy(self) -> None:
        self.destruido = True


class ElementoFalso:
    def __init__(self) -> None:
        self.listeners: list = []

    def addEventListener(self, evento, proxy):  # noqa: N802
        self.listeners.append((evento, proxy))

    def removeEventListener(self, evento, proxy):  # noqa: N802
        self.listeners.remove((evento, proxy))


class VentanaFalsa:
    def __init__(self) -> None:
        self.tareas: dict = {}
        self._siguiente = 0

    def setTimeout(self, funcion, _ms):  # noqa: N802
        self._siguiente += 1
        self.tareas[self._siguiente] = funcion
        return self._siguiente

    def clearTimeout(self, identificador):  # noqa: N802
        self.tareas.pop(identificador, None)


def test_liberar_quita_listeners_y_destruye_proxies():
    gestor = GestorEventos(ProxyFalso)
    elemento = ElementoFalso()
    gestor.escuchar(elemento, "click", lambda _e: None)
    gestor.escuchar(elemento, "submit", lambda _e: None)
    proxies = [proxy for _evento, proxy in elemento.listeners]

    gestor.liberar()

    assert elemento.listeners == []
    assert all(proxy.destruido for proxy in proxies)
    assert gestor.cantidad == 0


def test_temporizador_libera_proxy_al_ejecutar_y_al_cancelar():
    ventana = VentanaFalsa()
    creados: list = []

    def crear_proxy(funcion):
        creados.append(ProxyFalso(funcion))
        return creados[-1]

    temporizador = Temporizador(ventana, crear_proxy)
    ejecutadas: list = []
    temporizador.programar(lambda: ejecutadas.append(1), 100)
    temporizador.programar(lambda: ejecutadas.append(2), 100)  # Cancela la primera.
    assert creados[0].destruido

    (tarea,) = ventana.tareas.values()
    tarea()
    assert ejecutadas == [2]
    assert creados[1].destruido
