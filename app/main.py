import sys

def handle_exit(args): # exit the program
    sys.exit(0)

def handle_echo(args): # print
    print(args)

def handle_type(args): # check if the command is built-in
    if args in BUILTINS:
        print(f"{args} is a shell builtin")
    else:
        print(f"{args}: not found")

BUILTINS = {
    "exit": handle_exit,
    "echo": handle_echo,
    "type": handle_type,
}

def main():
    while True: # Read-Eval-Print Loop (REPL)
        sys.stdout.write("$ ") 
        command = input() # Read
        parts = command.split(maxsplit=1) # Parsing
        if not parts: # Check if empty input
            continue
        name = parts[0] # extract command
        args = parts[1] if len(parts) > 1 else "" # extract command arguments
        if name in BUILTINS: 
            BUILTINS[name](args) 
        else: 
            print(f"{name}: command not found") 


if __name__ == "__main__":
    main()
