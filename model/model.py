from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()

        filiali = self._dao.get_all_filiali()
        self.G.add_nodes_from(filiali)

        filiali_per_id = {filiale.id: filiale for filiale in filiali}

        for id1, id2, importo_medio in self._dao.get_collegamenti():
            peso = float(importo_medio)

            if peso >= threshold and id1 in filiali_per_id and id2 in filiali_per_id:
                self.G.add_edge(
                    filiali_per_id[id1],
                    filiali_per_id[id2],
                    weight=peso
                )

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return list(self.G.edges(data=True))
