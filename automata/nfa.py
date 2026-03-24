#INPUT
input = open("data/nfa/input.txt", "r")

N = int(input.readline())
states = input.readline().split()

M = int(input.readline())

transitions = {}
language = set()
accepted_logs = []

for _ in range(M):
    s_from, s_to, letter = input.readline().split()
    language.add(letter)

    if (s_from, letter) not in transitions:
        transitions[(s_from, letter)] = set()

    transitions[(s_from, letter)].add(s_to)

initial_state = input.readline().strip()

K = int(input.readline())
final_states = set(input.readline().split())

T = int(input.readline())
words = [input.readline().strip() for _ in range(T)]

print("NFA loaded successfully.")

# NFA
def check_nfa(word):
    current_states = [(initial_state, [])]

    for ch in word:
        next_states = []

        for state, path in current_states:
            if (state, ch) in transitions:
                for next_state in transitions[(state, ch)]:
                    new_path = path + [f"{state} --({ch})--> {next_state}"]
                    next_states.append((next_state, new_path))

        current_states = next_states
        
        if not current_states:
            break

    for state, path in current_states:
        if state in final_states:
            return "DA", path

    return "NU", []

#OUTPUT
output = open("data/nfa/output.txt", "w")


for word in words:
    result, path = check_nfa(word)
    output.write(result + "\n")
    if result == "DA":
        accepted_logs.append(f"For '{word}' word :\n" + " -> ".join(path))


output.write("\nLanguage: " + language.__str__() + "\n\n")


if accepted_logs:
    for log in accepted_logs:
        output.write(log + "\n\n")


print("NFA checked successfully.")

input.close()
output.close()