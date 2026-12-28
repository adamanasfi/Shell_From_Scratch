import sys
import os


def handle_exit(args): # exit the program
    sys.exit(0)

def handle_echo(args): # print
    print(args)

def handle_type(args): # check if the command is built-in
    if args in BUILTINS:
        print(f"{args} is a shell builtin")
        return
    executable_path = find_executable(args)
    if executable_path:
        print(f"{args} is {executable_path}")
        return
    print(f"{args}: not found")

def find_executable(name: str) -> str | None:
    path_env = os.getenv("PATH")
    if not path_env:
        return None
    directories = path_env.split(os.pathsep)
    for directory in directories:
        path = os.path.join(directory,name)
        if os.path.isfile(path) and os.access(path, os.X_OK):
            return path
    return None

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
