import sys
import os

def handle_exit(_args: list[str]) -> None: # exit the program
    sys.exit(0)

def handle_echo(args: list[str]) -> None: # print
    print(" ".join(args))

def handle_type(args: list[str]) -> None: 
    for arg in args:
        if arg in BUILTINS:
            print(f"{arg} is a shell builtin")
            continue
        executable_path = find_executable(arg)
        if executable_path:
            print(f"{arg} is {executable_path}")
            continue
        print(f"{arg}: not found")

def handle_pwd(_args: list[str]) -> None: # can work as an external executable
    print(os.getcwd())

def handle_cd(args: list[str]) -> None:
    if len(args) > 1:
        print("cd: too many arguments", file=sys.stderr)
        return
    destination = args[0] if args else os.getenv("HOME")
    if destination is None:
        print("cd: HOME not set", file=sys.stderr)
        return
    try:
        os.chdir(os.path.expanduser(destination))
    except OSError as e:
        print(f"cd: {destination}: {e.strerror}", file=sys.stderr)

    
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

def execute_external(executable_path: str, parts: list[str]) -> None:
    pid = os.fork()
    if pid == 0: # child process
        os.execv(executable_path, parts)
    else: # shell process (parent)
        os.waitpid(pid, 0)


BUILTINS = {
    "exit": handle_exit,
    "echo": handle_echo,
    "type": handle_type,
    "pwd": handle_pwd,
    "cd": handle_cd,
}


def main():
    while True: # Read-Eval-Print Loop (REPL)
        sys.stdout.write("$ ") 
        command = input() # Read
        parts = command.split() # Parsing
        if not parts: # Check if empty input
            continue
        name = parts[0] # extract command
        args = parts[1:] 
        if name in BUILTINS: 
            BUILTINS[name](args)
            continue
        executable_path = find_executable(name)
        if not executable_path:
            print(f"{name}: command not found")
            continue
        execute_external(executable_path, parts)
        



if __name__ == "__main__":
    main()
