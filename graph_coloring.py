import time

class MapColoring:

    def __init__(self, graph, color_limit, labels):
        self.graph = graph
        self.n = len(graph)
        self.max_color = color_limit
        self.labels = labels
        self.result = [0] * self.n

    def valid_color(self, node, color):

        for neighbor in range(self.n):
            if self.graph[node][neighbor] == 1 and self.result[neighbor] == color:
                return False

        return True

    def color_node(self, node_index):

        if node_index == self.n:
            return True

        print(f"\nMemproses simpul {self.labels[node_index]}")

        for color in range(1, self.max_color + 1):

            print(f"   mencoba warna {color} ...")
            time.sleep(0.3)

            if self.valid_color(node_index, color):

                self.result[node_index] = color
                print(f"   -> {self.labels[node_index]} diberi warna {color}")
                self.show_state()

                if self.color_node(node_index + 1):
                    return True

                print(f"   !! Backtrack pada simpul {self.labels[node_index]}")
                self.result[node_index] = 0

            else:
                print(f"   konflik, warna {color} tidak bisa digunakan")

        return False


    def show_state(self):
        print("   Kondisi graf sekarang:")
        for i in range(self.n):
            print(f"      {self.labels[i]} : {self.result[i]}")
        print("-" * 40)


    def start(self):

        print("=== Visualisasi Backtracking Graph Coloring ===")

        if not self.color_node(0):
            print("Tidak ada solusi.")
        else:
            print("\nSolusi ditemukan!")
            self.show_state()


graph_matrix = [
    [0,1,1,0],
    [1,0,1,1],
    [1,1,0,1],
    [0,1,1,0]
]

nodes = ["A","B","C","D"]
jumlah_warna = 3

solver = MapColoring(graph_matrix, jumlah_warna, nodes)
solver.start()