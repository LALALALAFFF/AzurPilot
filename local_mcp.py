"""Run the local AzurPilot MCP server over standard input/output only."""
import local_policy  # noqa: F401 - apply the desktop network policy to spawned workers too
import argparse
import asyncio
import os
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--control', action='store_true', help='Allow local task, device and configuration changes')
    args = parser.parse_args()
    os.chdir(Path(__file__).resolve().parent)
    # Reserve the original pipe for JSON-RPC before loading any game or logging modules.
    with os.fdopen(os.dup(sys.stdout.fileno()), 'w', encoding='utf-8') as output:
        os.dup2(sys.stderr.fileno(), sys.stdout.fileno())
        from module.mcp.local_stdio import serve
        asyncio.run(serve(output, args.control))


if __name__ == '__main__':
    main()
