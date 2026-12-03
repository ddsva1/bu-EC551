#NOT MY CODE
from pysat.formula import CNF
from pysat.solvers import Solver

# Load your DIMACS CNF file
cnf = CNF(from_file="cnf.cnf")

# Initialize the SAT solver (uses MiniSat/CaDiCaL under the hood)
with Solver(bootstrap_with=cnf) as solver:
    print("Solving test_F_sa1.cnf...\n")
    test_count = 0

    while solver.solve():
        test_count += 1
        model = solver.get_model()

        # Extract primary inputs A (var 1), B (var 2), C (var 3)
        a = 1 if 1 in model else 0
        b = 1 if 2 in model else 0
        c = 1 if 3 in model else 0

        print(f"Test {test_count}: (A, B, C) = ({a}, {b}, {c})")
        print(f"Full assignment: {model}\n")

        # Add a blocking clause on (A, B, C) to find the next unique test vector
        solver.add_clause([-model[0], -model[1], -model[2]])

    if test_count == 0:
        print("UNSAT: No test vector exists.")
    else:
        print(f"Done. Found {test_count} total test vectors.")
