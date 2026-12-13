#!/usr/bin/env bash
set -Eeuo pipefail

PROJECT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$PROJECT_DIR/venv"
PYTHON_VERSION="3.10.22"

echo "======================================"
echo "       Local Video Maker Setup"
echo "======================================"
echo

if ! command -v uv >/dev/null 2>&1; then
    echo "ERROR: uv is not installed."
    echo "Install it with: sudo pacman -S --needed uv"
    exit 1
fi

if [[ ! -f "$PROJECT_DIR/requirements.txt" ]]; then
    echo "ERROR: requirements.txt was not found."
    exit 1
fi

echo "Project: $PROJECT_DIR"
echo "Python:  $PYTHON_VERSION"
echo

echo "[1/4] Checking Python..."
uv python install "$PYTHON_VERSION"

if [[ -d "$VENV_DIR" ]]; then
    if [[ ! -x "$VENV_DIR/bin/python" ]]; then
        echo "ERROR: An existing venv folder is incomplete."
        echo "Please inspect it before removing or replacing it."
        exit 1
    fi

    EXISTING_VERSION="$("$VENV_DIR/bin/python" --version 2>&1)"
    if [[ "$EXISTING_VERSION" != "Python $PYTHON_VERSION" ]]; then
        echo "ERROR: Existing venv uses $EXISTING_VERSION."
        echo "Expected Python $PYTHON_VERSION."
        echo "The installer will not overwrite your existing environment."
        exit 1
    fi
else
    echo "[2/4] Creating virtual environment..."
    uv venv --python "$PYTHON_VERSION" "$VENV_DIR"
fi

echo
echo "[3/4] Installing project dependencies..."
uv pip install --python "$VENV_DIR/bin/python" \
    -r "$PROJECT_DIR/requirements.txt"

echo
echo "[4/4] Checking dependencies..."
uv pip check --python "$VENV_DIR/bin/python"

echo
echo "======================================"
echo "       Installation completed"
echo "======================================"
echo
echo "Activate the environment with:"
echo "source \"$VENV_DIR/bin/activate\""
echo
echo "Check Ollama with:"
echo "ollama list"
echo
echo "Run a test story with:"
echo "python gen_story.py \"A strange neighbour\""
echo

if ! command -v ollama >/dev/null 2>&1; then
    echo "WARNING: Ollama was not found. Install it separately."
elif ! curl -fsS http://localhost:11434/api/tags >/dev/null 2>&1; then
    echo "WARNING: Ollama is not currently responding."
    echo "Start it with: sudo systemctl start ollama"
fi

if [[ ! -f "$PROJECT_DIR/assets/kokoro/kokoro-v1.0.onnx" ]]; then
    echo
    echo "NOTE: Kokoro model files are missing."
    echo "Restore them into assets/kokoro/ before rendering videos."
fi
