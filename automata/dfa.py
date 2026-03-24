#INPUT
input = open("data/dfa/input.txt", "r")

N = int(input.readline())
states = input.readline().split()

M = int(input.readline())

transitions = {}
language = set()
accepted_logs = []

for _ in range(M):
    s_from, s_to, letter = input.readline().split()
    language.add(letter)
    transitions[(s_from, letter)] = s_to

initial_state = input.readline().strip()

K = int(input.readline())
final_states = set(input.readline().split())

T = int(input.readline())
words = [input.readline().strip() for _ in range(T)]

print("DFA loaded successfully.")

# DFA
def check_dfa(word):
    current = initial_state
    path = []

    for ch in word:
        if (current, ch) not in transitions:
            return "NU", []
            
        next_state = transitions[(current, ch)]
        
        path.append(f"{current} --({ch})--> {next_state}")
        
        current = next_state

    if current in final_states:
        return "DA", path
    else:
        return "NU", []

#OUTPUT
output = open("data/dfa/output.txt", "w")

for word in words:
    result, path = check_dfa(word)
    output.write(result + "\n")
    if result == "DA":
        log_entry = f"For '{word}' word :\n" + " -> ".join(path)
        accepted_logs.append(log_entry)


output.write("\nLanguage: " + language.__str__() + "\n\n")

if accepted_logs:
    for log in accepted_logs:
        output.write(log + "\n\n")

print("DFA checked successfully.")

input.close()
output.close()