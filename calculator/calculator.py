
import sys

def main():
  if len(sys.argv) != 3:
    print("Usage: calculator.py num1 num2")
    return

  try:
    num1 = float(sys.argv[1])
    num2 = float(sys.argv[2])
    sum_result = num1 + num2
    print(sum_result)
  except ValueError:
    print("Invalid input. Please provide numbers.")

if __name__ == "__main__":
  main()
