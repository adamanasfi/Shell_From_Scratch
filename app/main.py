import sys


def main():
    while True:
        sys.stdout.write("$ ") 
        command = input() # read
        # there should be an eval to check if the command is valid
        if command == "exit":
            break
        print(f"{command}: command not found") # print


if __name__ == "__main__":
    main()
