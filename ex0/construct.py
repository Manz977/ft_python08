import sys
import os
import site

#This function check if the virtual environment is atctive
#by checking if the path is different. If its that means the VM is active
def check_venv() -> bool:
    return sys.prefix != sys.base_prefix

#This checks if the script is am environment managed by uv
def is_uv_env() -> bool:
    return "UV_PROJECTS_ENVIROMENT" in os.environ

#this function return the full path to the environment
def venv_name() -> str:
    return os.path.basename(sys.prefix)

#This attempts to find where third-party packages are installed
def package_path() -> list:
    try:
        return site.getsitepackages()
    except Exception:
        return [site.getusersitepackages()]


def main() -> None:

    venv_name_arg = sys.argv[1] if len(sys.argv) > 1 else "matrix_env"
    """ Hello"""
    try:
        if check_venv():
            print()
            print("MATRIX STATUS: Welcome to the construct")
            print()
            print(f"Current Python: {sys.executable}")
            print(f"Virtual Environment: {venv_name()}")
            print(f"Environment Path: {sys.prefix}")
            print()
            print("\nSUCCESS: You're in an isolated environment!")
            print(
                "Safe to install packages without affecting the "
                "global system."
            )

            try:
                packages = site.getsitepackages()
                if packages:
                    print(f"Package installation path: {packages[0]}")
                else:
                    print(
                        f"Package installation path: "
                        f"\n{site.getusersitepackages()}"
                    )
            except Exception as e:
                print(f"Could not determine package path: {e}")
        else:
            print("MATRIX STATUS: You're still plugged in")
            print()
            print(f"Current Python: {sys.executable}")
            print("Virtual Environment: None detected\n")
            print("WARNING: You're in the global environment!\n"
                  "The machines can see everything you install.")
            print()

            print(f"To enter the construct, run:\n"
                  f"python -m venv {venv_name_arg}\n"
                  f"source {venv_name_arg}/bin/activate # On Unix\n"
                  f"{venv_name_arg}\\Scripts\\activate # On Windows\n")
            print("Then run this program again")
    except Exception as e:
        print(f"ERROR: An unexpected error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
