import os
import sys
import subprocess
import venv
from pathlib import Path

def setup_venv():
    """Sets up the virtual environment and installs requirements if necessary."""
    root_dir = Path(__file__).parent.absolute()
    venv_dir = root_dir / "venv"
    requirements_file = root_dir / "requirements.txt"
    
    # Determine the python executable in the venv
    if sys.platform == "win32":
        python_exe = venv_dir / "Scripts" / "python.exe"
    else:
        python_exe = venv_dir / "bin" / "python"

    # 1. Create venv if it doesn't exist
    if not venv_dir.exists():
        print(f"[*] Creating virtual environment in {venv_dir}...")
        venv.create(venv_dir, with_pip=True)
    
    # 2. Check if we are already running in the venv
    # Note: sys.prefix != venv_dir is a more standard check
    if sys.prefix != str(venv_dir):
        print("[*] Installing/Updating requirements...")
        try:
            # Upgrade pip
            subprocess.check_call([str(python_exe), "-m", "pip", "install", "--upgrade", "pip"], cwd=root_dir)
            # Install requirements
            if requirements_file.exists():
                subprocess.check_call([str(python_exe), "-m", "pip", "install", "-r", str(requirements_file)], cwd=root_dir)
            else:
                print(f"[!] Warning: {requirements_file} not found. Skipping dependency installation.")
        except subprocess.CalledProcessError as e:
            print(f"[!] Error during installation: {e}")
            sys.exit(1)

        print("[*] Restarting application within virtual environment...")
        # Re-run this script using the venv python
        try:
            # Using subprocess.run instead of os.execv for better Windows compatibility in some shells
            # but os.execv is cleaner for "handing off" the process.
            # On Windows, os.execv can be flaky. Let's use subprocess and exit.
            subprocess.run([str(python_exe)] + sys.argv, cwd=root_dir)
            sys.exit(0)
        except Exception as e:
            print(f"[!] Failed to restart in venv: {e}")
            sys.exit(1)

def start_backend():
    """Starts the FastAPI backend using uvicorn."""
    try:
        import uvicorn
    except ImportError:
        print("[!] Error: uvicorn not found in virtual environment. Make sure it's in requirements.txt.")
        sys.exit(1)

    print("[*] Starting backend server...")
    # Change directory to the root of the backend to ensure imports work correctly
    os.chdir(Path(__file__).parent.absolute())
    
    # Run uvicorn
    # app.main:app assumes there is a folder 'app' with 'main.py' containing 'app'
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    # Ensure we are in the correct directory if run from elsewhere
    os.chdir(Path(__file__).parent.absolute())
    
    setup_venv()
    start_backend()
