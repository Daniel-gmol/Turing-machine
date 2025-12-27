# Kaled Enríquez Trejo 			       
# Fidel Morales Briones 		 	     
# Daniel Emilio Molina García 		   

'''
The user has 4 options to select

1. 0^n1^n0^n n>=0 recognizer
2. Mirrored string recognizer
3. Unary multiplication
4. log2n binary operation (rounded downwards)

- The csv files define each transitions function
to recognize a language or make an operation, they must NOT be changed
- The definiton M of the Turing machine must Not be changed

- The test array can be changed as long as the inputs are part of the alphabet 
defined for the Turing machine in M

- debug is by default True so all reads will be printed
- 50 max_iterations are set

- Blank symbol for the Turing Mahcine is B,
but translated back to ' ' after the the string is processed
'''

from turing_machine import delta_read, process_string


def run_tests(language):
  if language == "1":
    # 0^n1^n0^n n>=0 recognizer
    Q = {0, 1, 2, 3, 4, 5}  # States
    F = {6}  # Final states
    alphabet = {0, 1}  # Alphabet
    gamma = {'x', 'X', 'y'}  # Tape symbols
    q0 = 0  # Initial state
    B = 'B'  # Blank symbol

    # Load transition function from 010.csv
    delta = delta_read('010.csv')
    M = (Q, alphabet, gamma, delta, q0, B, F)

    # Test strings for 0^n1^n0^n n>=0 recognition
    print("Running 0^n1^n0^n n>=0 recognizer tests:")
    tests = [
        '', '1', '0', '11', '00', '01', '10', '010', '0010', '0100', '0110', '001100', '000111000'
    ]  # Tests must belong to the input alphabet
    for w in tests:
      w = w.strip(' ')  # Remove empty spaces to avoid mistakes
      if len(w) == 0:  # Create blank tape if no input
        w = B
      result = process_string(M, w, 50, True)
      if result[0]:
        print(f'String {w} Accepted: {result[1]}\n')
      else:
        print(f'String {w} NOT accepted: {result[1]}\n')

  elif language == "2":
    # Mirrored string recognizer Turing machine
    Q = {0, 1, 2, 3, 4, 5, 6, 7}  # States
    F = {7}  # Final states
    alphabet = {0, 1}  # Alphabet
    gamma = {}  # Tape symbols
    q0 = 0  # Initial state
    B = 'B'  # Blank symbol

    # Load transition function from wwR.csv
    delta = delta_read('wwR.csv')
    M = (Q, alphabet, gamma, delta, q0, B, F)
    # Test strings for mirrored string recognition
    print("Running mirrored string recognizer tests:")
    tests = [
        '', ' ', '1', '0', '01', '10', '010', '0010', '0100', '0110', '000111000']  # Tests must belong to the input alphabet
    for w in tests:
      w = w.strip(' ')  # Remove empty spaces to avoid mistakes
      if len(w) == 0:  # Create blank tape if no input
        w = B
      result = process_string(M, w, 100, True)
      if result[0]:
        print(f'String {w} Accepted: {result[1]}\n')
      else:
        print(f'String {w} NOT accepted: {result[1]}\n')
        
  elif language == "3":
    # Unary Multiplication Turing machine
    Q = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}  # States
    F = {4}  # Final states
    alphabet = {'|', '*'}  # Alphabet
    gamma = {}  # Tape symbols
    q0 = 0  # Initial state
    B = 'B'  # Blank symbol

    # Load transition function from multiplication.csv
    delta = delta_read('multiplication.csv')
    M = (Q, alphabet, gamma, delta, q0, B, F)
    # Test strings unary multiplication
    print("Running unary multiplication:")
    tests = ['', ' ', '**', '|||*||*', '||*|||', '|||*|', '|||||*|']  # Tests must belong to the input alphabet
    for w in tests:
      w = w.strip(' ')  # Remove empty spaces to avoid mistakes
      if len(w) == 0:  # Create blank tape if no input
        w = B
      result = process_string(M, w, 200, True)
      if result[0]:
        print(f'String {w} Accepted: {result[1]}\n')
      else:
        print(f'String {w} NOT accepted: {result[1]}\n')

  elif language == "4":
    # log2n
    Q = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}  # States
    F = {9}  # Final states
    alphabet = {0, 1}  # Alphabet
    gamma = {'X', 'Y'}  # Tape symbols
    q0 = 0  # Initial state
    B = 'B'  # Blank symbol

    # Load transition function from log2n.csv
    delta = delta_read('log2n.csv')
    M = (Q, alphabet, gamma, delta, q0, B, F)

    # Test strings for log2n
    print("Running log2n operation (rounded downwards):")
    tests = [
        '', '1', '10', '100', '1000', '0', '111', '1010', '10001', '1111111'
    ]  # Tests must belong to the input alphabet
    for w in tests:
      w = w.strip(' ')  # Remove empty spaces to avoid mistakes
      if len(w) == 0:  # Create blank tape if no input
        w = B
      result = process_string(M, w, 100, True)
      if result[0]:
        print(f'String {w} Accepted: {result[1]}\n')
      else:
        print(f'String {w} NOT accepted: {result[1]}\n')
        
  else:
    print("Invalid choice. Please select '1' for 0^n1^n0^n n>=0 recognizer \n"
          "'2' for mirrored string recognizer.\n"
          "'3' for unary multiplication.\n"
          "'4' for log2n binary operation (rounded downwards).\n")


# Menu:
language_choice = input("Select which language to test (All blanks of the tape are erased ):\n"
                        "1. 0^n1^n0^n n>=0 recognizer\n"
                        "2. Mirrored string recognizer\n"
                        "3. Unary multiplication\n"
                        "4. log2n binary operation (rounded downwards)\n"
                        "Enter your choice (1, 2, 3, 4): ")
run_tests(language_choice)
