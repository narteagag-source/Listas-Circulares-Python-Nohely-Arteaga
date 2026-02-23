class Nodo:
    def __init__(self,dato):
        self.dato = dato
        self.siguiente = None

class ListaCircular:
    def __init__(self):
        self.cabeza = None

    def insertar(self, dato):
        nuevo = Nodo(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
            nuevo.siguiente = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente != self.cabeza:
                actual = actual.siguiente

            actual.siguiente = nuevo
            nuevo.siguiente = self.cabeza

    def recorrer(self):
        if self.cabeza is None:
            print("Lista vacia")
            return

        actual = self.cabeza
        while True:
            print(actual.dato, end=" -> ")
            actual = actual.siguiente
            if actual == self.cabeza:
                break
            print("(regresa al inicio)")

    def buscar(self, dato):
        if self.cabeza is None:
            return False

        actual = self.cabeza
        while True:
            if actual.dato == dato:
                return True
            actual = actual.siguiente
            if actual == self.cabeza:
                break
        return False

    def eliminar(self, dato):
        if self.cabeza is None:
            return

        actual = self.cabeza
        anterior = None

        while True:
            if actual.dato == dato:
                if anterior is None:
                    if actual.siguiente == self.cabeza:
                        self.cabeza = None
                    else:
                        temp = self.cabeza
                        while temp.siguiente != self.cabeza:
                            temp = temp.siguiente
                        self.cabeza = actual.siguiente
                        temp.siguiente = self.cabeza
                else:
                    anterior.siguiente = actual.siguiente
                return

            anterior = actual
            actual = actual.siguiente

            if actual == self.cabeza:
                break

if __name__ == "__main__":
    lista = ListaCircular()

    lista.insertar(10)
    lista.insertar(20)
    lista.insertar(30)

    print("Recorrido:")
    lista.recorrer()

    print("Buscar 20:", lista.buscar(20))

    print("Eliminar 20")
    lista.eliminar(20)

    lista.recorrer()


