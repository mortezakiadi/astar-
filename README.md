# astar

A* path finding on a text maze, run by one or more agents. Each agent is a Python process that reads the same maze, finds the cheapest path from its own start to its own goal, and prints the maze with its path drawn on it. The project also ships as a Docker image and as Kubernetes pods, one pod per agent.

This is classical AI search. Nothing in this repo learns from experience: there is no machine learning and no reinforcement learning.

## What it does

The maze and the agents are defined in one file, `maze_config.yaml`:

```
##############################
#   a     #              #   #
# ####    ########        #  #
#    #    #           b  #   #
#    ###     #####  ######   #
#      #   ###   #           #
#  o   #     #   #  #  #   ###
#     #####    #    #  # x   #
#              #       #     #
##############################
```

- `#` is a wall. Every other character is open floor.
- agent1 goes from `o` to `x` and draws its path with `*`.
- agent2 goes from `a` to `b` and draws its path with `.`.

Moves can go in eight directions. A straight step costs 1.0 and a diagonal step costs 1.7. The heuristic is the straight-line (Euclidean) distance to the goal. The agents plan independently. They do not avoid each other.

## Architecture

Each agent runs in its own pod and plans its own route. A metaplanner pod then reads all the finished routes from a shared volume and makes agents wait where they would collide. The metaplanner is the June 2020 addition, described further below.

![architecture](docs/architecture.png)

## Run it

You need Python 3 and PyYAML (`pip install pyyaml`).

```
python3 run_local.py agent1
python3 run_local.py agent2
```

`run_local.py` is a small helper. The solver itself reads its maze from `/etc/config/maze_config.yaml`, which is where Kubernetes mounts the ConfigMap. The helper points that path at the `maze_config.yaml` in this folder and then runs the solver unchanged.

The solver prints a very detailed trace of every step (about 11,000 lines for agent1). The final maze is at the end of the output.

## Results

These screenshots are real output from running the commands above.

**agent1, from `o` to `x`**

![agent1 result](docs/agent1-result.png)

**agent2, from `a` to `b`**

![agent2 result](docs/agent2-result.png)

**The start of agent1's trace.** It shows the maze, the first node being placed on the OPEN list with its heuristic value, and the first pop from the queue.

![agent1 trace](docs/agent1-trace.png)

In the run captured above, agent1 closed 78 nodes and agent2 closed 32 nodes before reaching their goals.

## Run it on Kubernetes

The Dockerfile builds a `python:3.7-buster` image, installs PyYAML, copies the Python files and runs `simpleai-maze.py`. The pod files expect that image to be published as `mkiadi2002/astar:v4`.

```
kubectl create -f agent1-cm.yaml     # maze and agent settings, as a ConfigMap
kubectl create -f agent1.yaml        # pod for agent1
kubectl create -f agent2.yaml        # pod for agent2
kubectl logs agent1
```

Each pod mounts the ConfigMap at `/etc/config/` and picks its settings by the `agent_name` environment variable. These Kubernetes steps are kept from the original project. They were not re-run when this README was written. The local run above was.

## June 2020 update: three agents and a metaplanner

The GitHub history stops in March 2020. Two later images are still on Docker Hub: `mkiadi2002/astar:v6` (June 2020) and `mkiadi2002/metaplanner:v1` (June 2020). Their code is in the `june-2020/` folder.

What changed:

- **Agents write their paths to a shared folder.** In `astar:v6` each agent saves its path as a list of coordinates (`agentN_path.txt`) and its drawn maze (`agentN.txt`) under `/usr/share/`, instead of only printing them.
- **A metaplanner reads those paths.** `metaplanner:v1` loads the paths of three agents and compares them step by step. When two agents would stand on the same cell at the same time, it makes one of them wait one step (`w`) and shifts the rest of that agent's path by one.

The Docker images do not contain a three-agent maze, so `june-2020/maze_config_3agents.yaml` is a new one made for this README. It adds a third agent (`c` to `d`) to the same maze.

### Run it

```
docker run -d --name agent1 -e agent_name=agent1 -v $PWD/config:/etc/config -v $PWD/share:/usr/share mkiadi2002/astar:v6
docker run -d --name agent2 -e agent_name=agent2 -v $PWD/config:/etc/config -v $PWD/share:/usr/share mkiadi2002/astar:v6
docker run -d --name agent3 -e agent_name=agent3 -v $PWD/config:/etc/config -v $PWD/share:/usr/share mkiadi2002/astar:v6
docker run -d --name meta   -v $PWD/share:/usr/share mkiadi2002/metaplanner:v1
```

Put `maze_config_3agents.yaml` in the `config` folder as `maze_config.yaml`. The metaplanner writes its result to `share/meta_planner_file.txt` (a copy is in `june-2020/meta_planner_output.txt`). Each container sleeps at the end, so stop them with `docker rm -f` when you are done. On Apple silicon add `--platform linux/amd64`.

### Results

Each agent finds its own cheapest path. The three agents ignore each other at this stage.

![three agents](docs/june2020-three-agents.png)

The metaplanner then finds that agent 1 and agent 3 would stand on the same cell, (5, 7), at step t2. It inserts one wait (`w` at step t2) for agent 3, which then follows agent 1 along the same corridor.

![metaplanner](docs/june2020-metaplanner.png)

In the output file, all three "priority" lines say "agent1" because the code writes that label for every line. Only the order of the lines tells which agent each refers to.

## Files

| File | Purpose |
| --- | --- |
| `simpleai-maze.py` | Main program. Defines the maze problem (moves, costs, heuristic), loads the config, runs A* and prints the path. |
| `traditional.py` | Search algorithms: breadth-first, depth-first, depth-limited, iterative deepening, uniform cost, greedy and A*. |
| `models.py` | Base classes for a search problem and its search nodes. |
| `utils.py` | Queues used by the searches, including the priority queue behind A*. |
| `local.py` | Local-search methods: hill climbing, beam, simulated annealing and genetic search. |
| `csp.py`, `arc.py` | Constraint-satisfaction solvers (backtracking, min-conflicts, arc consistency). |
| `run_local.py` | Helper that runs the solver on a laptop without Kubernetes. |
| `maze_config.yaml` | The maze and the two agents, for local runs. |
| `agent1-cm.yaml` | The same maze and agents as a Kubernetes ConfigMap. |
| `agent1.yaml`, `agent2.yaml` | Kubernetes pods for the two agents. |
| `pv.yaml`, `agent1-pvc.yaml` | Shared-volume files. The volume lines in the pod files are commented out, so these are unused. |
| `Dockerfile` | Container image. |
| `june-2020/` | Code from the later Docker Hub images: the agent that saves its path, the metaplanner, and a three-agent maze config. |
| `untitled0.py` | A saved printout from an early run, not code. |
| `list.py` | A scratch file with two small lists. |

The search and constraint modules follow the structure of the `simpleai` Python library. This project adds the maze solver, the YAML configuration, the Docker and Kubernetes setup, and the step-by-step printing.

## History

Written in March 2020.
