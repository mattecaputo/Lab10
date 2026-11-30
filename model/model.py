from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.grafo = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO

        self.grafo.clear()

        self._nodes = DAO.read_all_filiali()
        filiali_map = {f.id: f for f in self._nodes}
        self.grafo.add_nodes_from(self._nodes)

        aggregati = self._calcola_aggregati_bonifici()
        self._edges = []

        for (id_u, id_v), (somma, conteggio ) in aggregati.items():
            if id_u in filiali_map and id_v in filiali_map:
                peso = float(somma) / conteggio
                if peso >= float(threshold):
                    f_u = filiali_map[id_u]
                    f_v = filiali_map[id_v]
                    self.grafo.add_edge(f_u, f_v, weight = peso)
                    self._edges.append((f_u, f_v, peso))

        return self.grafo


    def _calcola_aggregati_bonifici(self):
        bonifici = DAO.read_all_bonifici()
        dict_calcolo_peso = {}

        for b in bonifici:
            u = b.id_filiale_origine
            v = b.id_filiale_destinazione

            if u == v:
                continue

            coppia = (u,v) if u < v else (v,u)
            valore = float(b.importo)

            if coppia not in dict_calcolo_peso:
                dict_calcolo_peso[coppia] = [valore, 1]
            else:
                dict_calcolo_peso[coppia][0] += valore
                dict_calcolo_peso[coppia][1] += 1

        return dict_calcolo_peso

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO
        return self.grafo.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return self.grafo.number_of_nodes()
    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        edges = []
        for u,v,dati in self.grafo.edges(data = True):
            edges.append((u,v, float(dati['weight'])))

        return edges
