import argparse
from graph import read_graph
from bellman_ford import bellman_ford, reconstruct_path


def main():
    parser = argparse.ArgumentParser(
        description="Algorithme de Bellman-Ford"
    )

    parser.add_argument("file", help="Chemin du fichier graphe")
    parser.add_argument("source", nargs="?", help="Sommet source")

    args = parser.parse_args()

    try:
        nodes, edges = read_graph(args.file)
        source = args.source if args.source is not None else nodes[0]

        distances, predecessors, negative_cycle = bellman_ford(
            nodes, edges, source
        )

        print(f"\nPlus courts chemins depuis le noeud {source} :\n")

        if negative_cycle:
            print("Attention : cycle de poids négatif détecté.")
            return

        for node in nodes:
            if node == source:
                continue

            if distances[node] == float("inf"):
                print(f"Vers {node} : inaccessible")
            else:
                path = reconstruct_path(predecessors, source, node)
                distance = f"{distances[node]:g}"
                print(
                    f"Vers {node} : distance = {distance}, "
                    f"chemin : {' -> '.join(path)}"
                )

    except OSError as error:
        print(f"Erreur de lecture : {error}")
    except ValueError as error:
        print(f"Erreur : {error}")


if __name__ == "__main__":
    main()
