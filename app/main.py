import sys


def main():
    while True:
        sys.stdout.write("$ ") 
        command = input() # read
        if command == "exit": # eval
            break
        elif command.startswith("echo "): # eval
            print(command[5:]) # print
        else: # eval
            print(f"{command}: command not found") # print


if __name__ == "__main__":
    main()
