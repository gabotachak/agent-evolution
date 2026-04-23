import random

STATE_MAP = {"00": "A", "01": "B", "10": "C", "11": "D"}
STATE_INDEX = {"A": 0, "B": 1, "C": 2, "D": 3}


def _sanitize(code: str) -> str:
    return "".join(c for c in code if c in "01")


class Globito:
    def __init__(self, machine_code: str):
        self.machine_code = _sanitize(machine_code)
        triads = [self.machine_code[i:i+3] for i in range(0, len(self.machine_code), 3)]
        self.transitions = {}
        states = ["A", "B", "C", "D"]
        for i, state in enumerate(states):
            t0 = triads[i * 2]
            t1 = triads[i * 2 + 1]
            self.transitions[state] = {
                "0": (STATE_MAP[t0[:2]], t0[2]),
                "1": (STATE_MAP[t1[:2]], t1[2]),
            }

    def reproduce(self, other: "Globito") -> tuple["Globito", "Globito"]:
        n = len(self.machine_code)
        crossover = random.randint(0, n)
        mutation_a = random.randint(0, n - 1)
        mutation_b = random.randint(0, n - 1)

        def flip(code: str, pos: int) -> str:
            bits = list(code)
            bits[pos] = "1" if bits[pos] == "0" else "0"
            return "".join(bits)

        code_a = self.machine_code[:crossover] + other.machine_code[crossover:]
        code_b = other.machine_code[:crossover] + self.machine_code[crossover:]

        code_a = flip(code_a, mutation_a)
        code_b = flip(code_b, mutation_b)

        return Globito(code_a), Globito(code_b)

    def __add__(self, other: "Globito") -> tuple["Globito", "Globito"]:
        return self.reproduce(other)

    def run(self, environment: str) -> tuple[str, str]:
        state = "A"
        states_visited = [state]
        output_bits = []

        for bit in environment:
            dest, out = self.transitions[state][bit]
            output_bits.append(out)
            states_visited.append(dest)
            state = dest

        return "".join(output_bits), " -> ".join(states_visited)

    def fitness(self, environment: str, output: str) -> tuple[int, int]:
        # Compare output[:n-1] vs environment[1:] (shift left 1)
        shifted = environment[1:]
        predicted = output[:len(shifted)]
        hits = sum(a == b for a, b in zip(shifted, predicted))
        return hits, len(shifted)

    def process(self, environment: str) -> tuple[str, str]:
        output, states = self.run(environment)
        hits, total = self.fitness(environment, output)
        print(f"Genetico : {self.machine_code}")
        print(f"Ambiente : {environment}")
        print(f"Output   : {output}")
        print(f"Estados  : {states}")
        print(f"Fitness  : {hits}/{total} aciertos ({100 * hits / total:.1f}%)")
        print("-" * 50)
        return output, states, hits, total


if __name__ == "__main__":
    ENVIRONMENT = "10100101000"

    g_challenger = Globito("011100110011111001000010")
    g_best = Globito("011100110011111001000011")

    g_challenger.process(ENVIRONMENT)
    g_best.process(ENVIRONMENT)


    hijos = g_challenger + g_best

    for i, child in enumerate(hijos, 1):
        print(child.process(ENVIRONMENT))
