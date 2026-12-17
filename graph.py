from decimal import Decimal, InvalidOperation


def read_graph(filename):
    nodes = []
    edges = []
    known_nodes = set()

    # Lecture du fichier ligne par ligne
    with open(filename, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            parts = line.split()

            if not parts:
                continue

            # Vérification du format de chaque arête
            if len(parts) != 3:
                raise ValueError(f"Format incorrect à la ligne {line_number}")

            start, end, weight = parts

            # Conversion et validation du poids
            try:
                weight = Decimal(weight)
            except InvalidOperation:
                raise ValueError(f"Poids invalide à la ligne {line_number}")

            if not weight.is_finite():
                raise ValueError(f"Poids invalide à la ligne {line_number}")

            # Ajout des sommets sans doublons
            for node in (start, end):
                if node not in known_nodes:
                    nodes.append(node)
                    known_nodes.add(node)

            edges.append((start, end, weight))

    if not nodes:
        raise ValueError("Le graphe est vide.")

    return nodes, edges
