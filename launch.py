#!/usr/bin/env python3
"""Dwell server launcher: loads .env into os.environ, then starts server.py.

Run with:  python3 launch.py
Keeps secrets out of the shell command line while letting the server read
GROQ_API_KEY, OWNER_TOKEN and the measurement tuning values from .env.
"""
import os
import sys


def load_env() -> None:
    env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
    if not os.path.exists(env_path):
        print("No .env found; integrations that need credentials stay unavailable.", file=sys.stderr)
        return
    with open(env_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, value = line.partition("=")
                key = key.strip()
                if key:
                    os.environ[key] = value.strip()


if __name__ == "__main__":
    load_env()
    os.execvp(sys.executable, [sys.executable, "server.py"] + sys.argv[1:])
