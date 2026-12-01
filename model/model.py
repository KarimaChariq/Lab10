from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
        self._filiali_map = {}

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()
        self._filiali_map = DAO.get_filiali() or {}
        self._nodes = list(self._filiali_map.values())
        self.G.add_nodes_from(self._nodes)

        collegamenti = DAO.get_collegamenti() or []
        for coll in collegamenti:
            num_bonifici = coll["num_bonifici"]
            if num_bonifici <= 0:
                continue

            importo_medio = coll["somma_importi"] / num_bonifici
            if importo_medio >= threshold:
                f1 = self._filiali_map.get(coll["id_f1"])
                f2 = self._filiali_map.get(coll["id_f2"])
                if f1 is not None and f2 is not None:
                    self.G.add_edge(f1, f2, weight=importo_medio)

        self._edges = list(self.G.edges(data=True))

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
