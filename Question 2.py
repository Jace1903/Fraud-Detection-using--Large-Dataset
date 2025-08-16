import sys
import os

DEBUG = True

class Graph_to_CNF():
    def __init__(self, input_file):
        self.graph = {}
        i = 1
        with open(input_file, "r") as f:
            for line in f:
                data = list(map(int, line.split()))
                self.graph[i] = data
                i += 1
        if DEBUG:
            print("Graph: \n{}\n".format(self.graph))

    def generatecnf(self):
        num_nodes = len(self.graph)
        clauses = []

        def var(node, color):
            return 3 * (node - 1) + color

        # 1. Each node must have at least one color
        for node in self.graph:
            clauses.append([var(node, 1), var(node, 2), var(node, 3)])

        # 2. Each node cannot have two colors simultaneously
        for node in self.graph:
            clauses.append([-var(node, 1), -var(node, 2)])
            clauses.append([-var(node, 1), -var(node, 3)])
            clauses.append([-var(node, 2), -var(node, 3)])

        # 3. Connected nodes must not share the same color
        for node in self.graph:
            for neighbor in self.graph[node]:
                if node < neighbor:  # to avoid duplicate edges
                    clauses.append([-var(node, 1), -var(neighbor, 1)])
                    clauses.append([-var(node, 2), -var(neighbor, 2)])
                    clauses.append([-var(node, 3), -var(neighbor, 3)])

        # Output in DIMACS CNF format
        num_vars = 3 * num_nodes
        num_clauses = len(clauses)

        output_filename = os.path.splitext(os.path.basename(sys.argv[1]))[0] + "_output.cnf"
        output_path = os.path.join("C:/Users/jacel/Desktop/Data_Science/Fraud_Detection", output_filename)

        with open(output_path, "w") as out:
            out.write(f"p cnf {num_vars} {num_clauses}\n")
            for clause in clauses:
                out.write("{} 0\n".format(' '.join(map(str, clause))))

        print(f"CNF output saved to {output_path}")

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("Usage: {} [INPUT_FILE]".format(sys.argv[0]))
        exit(0)

    input_path = sys.argv[1]
    if not os.path.exists(input_path):
        print(f"Input file {input_path} does not exist.")
        exit(0)

    graph_to_cnf = Graph_to_CNF(input_path)
    graph_to_cnf.generatecnf()
