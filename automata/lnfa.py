#INPUT
input = open("data/lnfa/input.txt", "r")

N = int(input.readline())
states = input.readline().split()

M = int(input.readline())

transitions = {}
language = set()
accepted_logs = []

for _ in range(M):
    s_from, s_to, letter = input.readline().split()

    if (s_from, letter) not in transitions:
        transitions[(s_from, letter)] = set()

    transitions[(s_from, letter)].add(s_to)
    if letter != "lambda": 
        language.add(letter)

initial_state = input.readline().strip()

K = int(input.readline())
final_states = set(input.readline().split())

T = int(input.readline())
words = [input.readline().strip() for _ in range(T)]

print("L-NFA loaded successfully.")


def lambda_closure_with_path(state_path_pairs):
    stack = list(state_path_pairs)
    closure = {}
    
    for state, path in state_path_pairs:
        closure[state] = path

    while stack:
        state, path = stack.pop()

        if (state, "lambda") in transitions:
            for next_state in transitions[(state, "lambda")]:
                if next_state not in closure:
                    new_path = path + [f"{state} --(lambda)--> {next_state}"]
                    closure[next_state] = new_path
                    stack.append((next_state, new_path))

    return [(s, p) for s, p in closure.items()]

# L-NFA
def check_lnfa(word):
    current_states = lambda_closure_with_path([(initial_state, [])])

    for ch in word:
        next_states = []

        for state, path in current_states:
            if (state, ch) in transitions:
                for next_state in transitions[(state, ch)]:
                    new_path = path + [f"{state} --({ch})--> {next_state}"]
                    next_states.append((next_state, new_path))

        current_states = lambda_closure_with_path(next_states)

        if not current_states:
            break

    for state, path in current_states:
        if state in final_states:
            return "DA", path

    return "NU", []


#OUTPUT
output = open("data/lnfa/output.txt", "w")

for word in words:
    result, path = check_lnfa(word)
    output.write(result + "\n")
    if result == "DA":
        accepted_logs.append(f"For '{word}' word :\n" + " -> ".join(path))


output.write("\nLanguage: " + language.__str__() + "\n\n")


if accepted_logs:
    for log in accepted_logs:
        output.write(log + "\n\n")



print("L-NFA checked successfully.")

input.close()
output.close()