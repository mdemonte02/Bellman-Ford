def bellman_ford(nodes, edges, source):
    if source not in nodes:
        raise ValueError("Le sommet source n'existe pas.")

    # Initialisation des distances et des prédécesseurs
    distances = {node: float("inf") for node in nodes}
    predecessors = {node: None for node in nodes}

    distances[source] = 0

    # Relaxation des arêtes au maximum V - 1 fois
    for _ in range(len(nodes) - 1):
        updated = False

        for start, end, weight in edges:
            if distances[start] != float("inf"):
                new_distance = distances[start] + weight

                if new_distance < distances[end]:
                    distances[end] = new_distance
                    predecessors[end] = start
                    updated = True

        # Arrêt si aucune distance n'est améliorée
        if not updated:
            break

    # Détection d'un cycle de poids négatif
    for start, end, weight in edges:
        if distances[start] != float("inf"):
            if distances[start] + weight < distances[end]:
                return distances, predecessors, True

    return distances, predecessors, False


# Reconstruction du chemin à partir des prédécesseurs
def reconstruct_path(predecessors, source, destination):
    path = []
    current = destination

    while current is not None:
        path.append(current)

        if current == source:
            return path[::-1]

        current = predecessors[current]

    return []
