#!/usr/bin/bash
set -e

uv venv .venv
uv pip install dist/pw_helper-0.1.0-py3-none-any.whl
uv pip install dist/pw_demo-0.1.0-py3-none-any.whl
