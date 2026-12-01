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
        testo = self._view.importo_medio_minimo.value

        if testo is None or not testo.strip():
            self._view.show_alert("Inserisci un importo medio minimo.")
            return

        try:
            soglia = float(testo.strip().replace(",", "."))
            if soglia < 0:
                raise ValueError
        except ValueError:
            self._view.show_alert(
                "Inserisci un importo valido, maggiore o uguale a zero."
            )
            return

        try:
            self._model.costruisci_grafo(soglia)
        except Exception as errore:
            self._view.show_alert(f"Errore durante l'analisi: {errore}")
            return

        lista = self._view.lista_visualizzazione.controls
        lista.clear()

        lista.append(
            ft.Text(f"Numero di filiali: {self._model.get_num_nodes()}")
        )
        lista.append(
            ft.Text(f"Numero di collegamenti: {self._model.get_num_edges()}")
        )
        lista.append(ft.Divider())

        collegamenti = self._model.get_all_edges()

        if not collegamenti:
            lista.append(
                ft.Text("Nessun collegamento raggiunge la soglia impostata.")
            )
        else:
            for filiale1, filiale2, dati in collegamenti:
                lista.append(
                    ft.Text(
                        f"{filiale1} ↔ {filiale2}: "
                        f"€ {dati['weight']:.2f}"
                    )
                )

        self._view.update()
