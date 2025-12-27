import pandas as pd
from typing import Union
'''
  process_string: function that processes a string under the definition of the
        automaton M
  params:
    list M: List with 7 elements contatining the seventuple that defines an automaton
    string w: string to be processed
    iters: max numbers of reads
    debug: if true, prints all transitions in the form, q_1: Bw_0w_1 ... w_i ... w_nB
    returns: boolean indicating if it reached a final state, and the resulting tape after halts
'''


def process_string(M: tuple, w: str, iters: Union[int, None],
                   debug: bool) -> tuple:
  
  Q, alphabet, gamma, delta, q0, B, F = M # Elements of the automaton M
  
  current_state = q0 # Initialize state
  
  # Read symbols moving right - left
  n = 0
  while current_state not in F:
    
    # Take current lenght of word to add if necessary
    word_len = len(w)
    # Read symbol
    symbol = w[n]


    # Print state and current word if debug enabled 
    if debug:
      print(f'q{current_state} :  {w[:n]}\033[4m{w[n]}\033[0m{w[n + 1:]}')  

    # Transition from state and input
    try:
      current_state, write, move = delta(current_state, symbol)   
    except Exception as e:
      print(e)  # if no transition defined: halt
      break

    # Update the tape (word)
    w = w[:n] + write + w[n + 1:]

    # Move the head Right or Left if reading symbol
    if move == 'R':
      n += 1
      if n == word_len:  # Add blank if it reaches end of world *word 
        w += B
    elif move == 'L':
      n -= 1
      if n < 0:  # Add blank if it tries to go beyond the start
        w = B + w
        n = 0

    # Check iterations left to read more symbols
    if iters is not None:
      iters -= 1
      if iters == 0:
        print("Halted after reaching maximum computations")
        break

  # At completion, determine if a final state has been reached
  is_final = current_state in F
  w = w.strip(B)
  
  return is_final, w


'''
  delta_read: Creates the transition function (delta) from a CSV file
  params:
    csv_path: Path to the table as CSV file
    returns: A function for the transitions
'''


def delta_read(csv_path):
  delta_table = pd.read_csv(csv_path)  # Read the transition table from a CSV
  # Transitions
  def delta(q, a):
    # Verify if the element (q, a) in QXS, otherwise, throw an error
    try:
      values = delta_table[a][q] # get transition as {state,write,move}
      values = values.split(',')
      q = values[0]
      write = values[1]
      move = values[2]
      return int(q), write, move
    except Exception:
      raise ValueError(
          'Transition ({}, {}) not defined'.format(q, a)) from None

  return delta
