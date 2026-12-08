"""Run the maze solver on a laptop, without Kubernetes.

simpleai-maze.py reads its maze from /etc/config/maze_config.yaml (where the
Kubernetes ConfigMap is mounted). This helper points that path at the
maze_config.yaml next to this file, then runs the solver unchanged.

Usage: python3 run_local.py [agent1|agent2]
"""
import builtins
import os
import runpy
import sys

here = os.path.dirname(os.path.abspath(__file__))
os.environ["agent_name"] = sys.argv[1] if len(sys.argv) > 1 else "agent1"

_open = builtins.open


def _patched_open(path, *args, **kwargs):
    if path == "/etc/config/maze_config.yaml":
        path = os.path.join(here, "maze_config.yaml")
    return _open(path, *args, **kwargs)


builtins.open = _patched_open
runpy.run_path(os.path.join(here, "simpleai-maze.py"), run_name="__main__")
