import sys

if __name__ == "__main__":
  mode = sys.argv[1]
  if mode == "dfa":
    import automata.dfa as dfa
  elif mode == "nfa":
    import automata.nfa as nfa
  elif mode == "lnfa":
    import automata.lnfa as lnfa
  else:
    print("Invalid mode. Use 'dfa', 'nfa', or 'lnfa'.")