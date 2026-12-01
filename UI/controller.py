import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        testo_soglia = (self._view.importo_medio_minimo.value or "").strip()
        if not testo_soglia:
            self._view.show_alert("Inserire un importo medio minimo valido.")
            return

        try:
            soglia = float(testo_soglia.replace(",", "."))
        except ValueError:
            self._view.show_alert("L'importo inserito deve essere un valore numerico valido.")
            return

        self._model.costruisci_grafo(soglia)

        num_nodi = self._model.get_num_nodes()
        num_archi = self._model.get_num_edges()
        archi = self._model.get_all_edges()

        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di filiali (nodi): {num_nodi}")
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di collegamenti (archi): {num_archi}")
        )

        for f1, f2, attr in archi:
            peso = attr.get("weight", 0.0)
            peso_fmt = f"{peso:.2f}".replace(".", ",")
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"• {f1} <-> {f2} | Importo medio: € {peso_fmt}")
            )

        self._view.update()
