# Awesome Spatial Agent Simulation

A curated list of open source frameworks, simulators, reinforcement-learning environments, datasets and papers for simulating many agents that move and interact in space, and for learning in such simulations.

Many questions about people, robots and vehicles depend on how large numbers of individuals move through a shared space and react to one another: how a crowd leaves a station, how a robot should pass people in a corridor, how drivers merge, or how a town of simulated residents organises its day. **Agent-based modelling frameworks** give each individual its own state and rules on a grid, a continuous plane, a network or a map. **Pedestrian and crowd simulators** implement locomotion models such as the social force model and reciprocal collision avoidance. **Social navigation** tools place a robot among simulated people and score how it behaves. **Multi-agent reinforcement-learning environments** and **driving simulators** turn these worlds into training and benchmark tasks, **traffic and mobility simulators** scale them up to whole road networks and cities, and a newer group of projects drives agents with **large language models**. This list collects open projects in each of these areas, plus trajectory datasets and the papers behind them.

Entries are ordered alphabetically within each section. Entries marked "(maintained by the list authors)" are disclosed in [Disclosure](#disclosure).

## Contents

- [Agent-based modelling frameworks](#agent-based-modelling-frameworks)
- [Pedestrian and crowd simulation](#pedestrian-and-crowd-simulation)
- [Social navigation among people](#social-navigation-among-people)
- [Multi-agent reinforcement-learning environments](#multi-agent-reinforcement-learning-environments)
- [Multi-robot and swarm simulators](#multi-robot-and-swarm-simulators)
- [Driving agent simulators](#driving-agent-simulators)
- [Traffic and mobility simulators](#traffic-and-mobility-simulators)
- [LLM-driven generative agents](#llm-driven-generative-agents)
- [Trajectory datasets and analysis](#trajectory-datasets-and-analysis)
- [Papers](#papers)
- [Related lists](#related-lists)

## Agent-based modelling frameworks

- [ABSESpy](https://github.com/SongshGeoLab/ABSESpy) - Python framework, built as an extension of Mesa, for agent-based models of social-ecological systems in which agents interact with raster and vector spaces.
- [AgentPy](https://github.com/jofmi/agentpy) - Python framework for building and analysing agent-based models, with grid and continuous spaces, networks, experiments and parameter sampling.
- [Agents.jl](https://github.com/JuliaDynamics/Agents.jl) - Julia framework for agent-based modelling with grid, continuous, graph and OpenStreetMap spaces.
- [FLAME GPU 2](https://github.com/FLAMEGPU/FLAMEGPU2) - Agent-based modelling framework that runs models on NVIDIA GPUs, with CUDA C++ and Python interfaces.
- [GAMA](https://github.com/gama-platform/gama) - Modelling and simulation platform for spatially explicit agent-based models, with its own modelling language (GAML) and support for GIS data.
- [JUNE](https://github.com/IDAS-Durham/JUNE) - Individual-based epidemiological simulation that places a synthetic population in households, schools, workplaces and other venues within a real geography.
- [krABMaga](https://github.com/krABMaga/krABMaga) - Rust library for agent-based simulation, with parallel execution and optional visualisation through the Bevy game engine.
- [MASON](https://github.com/eclab/mason) - Java library for discrete-event multi-agent simulation, with optional 2D and 3D visualisation (Academic Free License).
- [Mesa](https://github.com/mesa/mesa) - Python library for agent-based modelling with grid, continuous and network spaces and browser-based visualisation.
- [Mesa-Frames](https://github.com/mesa/mesa-frames) - Extension of Mesa that stores agents in Polars DataFrames so that updates to large populations are vectorised.
- [Mesa-Geo](https://github.com/mesa/mesa-geo) - GIS extension for Mesa in which agents carry geometries and interact with vector and raster layers.
- [NetLogo](https://github.com/NetLogo/NetLogo) - Programmable multi-agent modelling environment built around mobile turtles, grid patches and links, with a library of example models.
- [pyNetLogo](https://github.com/quaquel/pyNetLogo) - Python interface for loading, running and querying NetLogo models, for example in experiments and sensitivity analysis.
- [Repast4Py](https://github.com/Repast/repast4py) - Python agent-based modelling framework for simulations distributed across processes with MPI.

## Pedestrian and crowd simulation

- [JuPedSim](https://github.com/PedestrianDynamics/jupedsim) - Pedestrian dynamics simulator with a Python interface and several operational models, including collision-free speed and social force models.
- [lightsfm](https://github.com/robotics-upo/lightsfm) - Lightweight C++ library implementing the social force model for pedestrian motion.
- [Menge](https://github.com/MengeCrowdSim/Menge) - C++ crowd simulation framework that splits goal selection, path planning and local collision avoidance into interchangeable components.
- [pedsim_ros](https://github.com/srl-freiburg/pedsim_ros) - ROS packages that wrap a social-force pedestrian simulator, used to add moving people and groups to robot simulations.
- [PySocialForce](https://github.com/yuxiang-gao/PySocialForce) - Python implementation of an extended social force model for crowd simulation in social navigation research.
- [Python-RVO2](https://github.com/sybrenstuvel/Python-RVO2) - Python bindings for the RVO2 reciprocal collision avoidance library.
- [Recast Navigation](https://github.com/recastnavigation/recastnavigation) - Navigation-mesh generation and path-finding toolset whose DetourCrowd module steers groups of agents and resolves collisions between them.
- [RVO2](https://github.com/snape/RVO2) - C++ library implementing optimal reciprocal collision avoidance (ORCA) for large numbers of agents in the plane.
- [RVO2-3D](https://github.com/snape/RVO2-3D) - C++ library implementing optimal reciprocal collision avoidance for agents moving in three dimensions.
- [SPACiSS](https://github.com/maprdhm/SPACiSS) - Simulation of pedestrians and an autonomous car in shared spaces, built on pedsim_ros and the social force model.
- [Vadere](https://gitlab.lrz.de/vadere/vadere) - Java framework for microscopic pedestrian and crowd simulation, with several locomotion models and visualisation and analysis tools.

## Social navigation among people

- [Arena-Rosnav](https://github.com/Arena-Rosnav/arena-rosnav) - ROS-based platform for training and benchmarking classical and deep-RL robot navigation planners in simulated environments with pedestrians.
- [CrowdNav](https://github.com/vita-epfl/CrowdNav) - Crowd simulator and deep-RL policies, including CADRL and SARL, for robot navigation among simulated pedestrians.
- [CrowdNav++](https://github.com/Shuijing725/CrowdNav_Prediction_AttnGraph) - Reinforcement-learning code for robot crowd navigation that combines human trajectory prediction with an attention-based interaction graph.
- [DRL-VO](https://github.com/TempleRAIL/drl_vo_nav) - ROS code for a deep-RL navigation policy that uses a velocity-obstacle reward to move through crowded dynamic scenes.
- [gym-collision-avoidance](https://github.com/mit-acl/gym-collision-avoidance) - Multi-agent collision-avoidance environment with trained CADRL and GA3C-CADRL policies and RVO baselines.
- [Habitat-Lab](https://github.com/facebookresearch/habitat-lab) - Library for training embodied agents in 3D scenes, including social navigation and rearrangement tasks with simulated humanoids.
- [HuNavSim](https://github.com/robotics-upo/hunav_sim) - ROS 2 simulator of human navigation behaviours, driven by the social force model with configurable reactions to robots, for benchmarking human-aware navigation.
- [SEAN 2.0](https://github.com/yale-sean/social_sim_ros) - ROS side of the Social Environment for Autonomous Navigation, which pairs a Unity pedestrian simulator with robot navigation scenarios and metrics.
- [Social-Navigation-PyEnvs](https://github.com/TommasoVandermeer/Social-Navigation-PyEnvs) - PyGame and Gymnasium environments for training robots among crowds driven by several human motion models.
- [SocialGym 2](https://github.com/ut-amrl/SocialGym2) - Lightweight multi-robot social navigation simulator and benchmark built on ROS and the Gym interface.
- [SocNavBench](https://github.com/CMU-TBD/SocNavBench) - Simulation testing framework that evaluates social navigation planners on scenarios curated from real pedestrian datasets.
- [SocNavGym](https://github.com/gnns4hri/SocNavGym) - Gymnasium environment for training and evaluating social navigation agents among simulated humans, groups and objects.

## Multi-agent reinforcement-learning environments

- [BenchMARL](https://github.com/facebookresearch/BenchMARL) - Library for benchmarking multi-agent reinforcement-learning algorithms on tasks such as VMAS, MPE, SMACv2 and Melting Pot with shared configurations.
- [DeepMind Lab2D](https://github.com/google-deepmind/lab2d) - C++ and Lua engine for defining 2D grid-world environments, used as the basis of Melting Pot.
- [Flatland](https://github.com/flatland-association/flatland-rl) - Multi-agent environment for scheduling and rerouting trains on a grid railway network.
- [JaxMARL](https://github.com/bold-lab-ai/JaxMARL) - JAX implementations of multi-agent environments, including MPE, Overcooked and SMAX, together with baseline algorithms.
- [Level-Based Foraging](https://github.com/semitable/lb-foraging) - Grid-world environment in which agents must cooperate to collect food items whose level exceeds their own.
- [MAgent2](https://github.com/Farama-Foundation/MAgent2) - Engine and reference environments for grid-world simulations with very large numbers of agents, such as battles and pursuit.
- [Melting Pot](https://github.com/google-deepmind/meltingpot) - Suite of multi-agent test scenarios that measure how learned populations generalise to unfamiliar co-players in social situations.
- [MPE2](https://github.com/Farama-Foundation/MPE2) - Multi-particle environments in which agents move, communicate and push each other around fixed landmarks, maintained with the PettingZoo API.
- [Multi-Agent Emergence Environments](https://github.com/openai/multi-agent-emergence-environments) - Environment generation code for the hide-and-seek experiments on emergent tool use (archived).
- [Neural MMO](https://github.com/NeuralMMO/environment) - Multi-agent environment modelled on online role-playing games, with large populations foraging, fighting and trading on a tile map.
- [Overcooked-AI](https://github.com/HumanCompatibleAI/overcooked_ai) - Cooperative kitchen environment for studying coordination between agents and between agents and humans.
- [PettingZoo](https://github.com/Farama-Foundation/PettingZoo) - Standard Python API for multi-agent reinforcement-learning environments, with reference environments.
- [POGEMA](https://github.com/Cognitive-AI-Systems/pogema) - Partially observable grid environment for many agents, used to train and benchmark learned multi-agent path finding.
- [RWARE](https://github.com/semitable/robotic-warehouse) - Multi-robot warehouse environment in which robots cooperate to fetch and deliver requested shelves.
- [Sequential Social Dilemma Games](https://github.com/eugenevinitsky/sequential_social_dilemma_games) - Grid-world environments such as Harvest and Cleanup for studying cooperation in multi-agent reinforcement learning.
- [SMACv2](https://github.com/oxwhirl/smacv2) - Cooperative StarCraft II micromanagement benchmark with randomised start positions and unit types.
- [Unity ML-Agents](https://github.com/Unity-Technologies/ml-agents) - Toolkit for using Unity scenes as training environments, with support for cooperative and competitive multi-agent settings.
- [VMAS](https://github.com/proroklab/VectorizedMultiAgentSimulator) - Vectorised 2D physics simulator in PyTorch with a set of multi-robot scenarios for multi-agent reinforcement learning.

## Multi-robot and swarm simulators

- [ARGoS](https://github.com/ilpincy/argos3) - Parallel, multi-engine simulator for large swarms of heterogeneous robots.
- [Crazyswarm2](https://github.com/IMRCLab/crazyswarm2) - ROS 2 software for flying swarms of Crazyflie quadcopters, with a simulation back-end for testing without hardware.
- [gym-pybullet-drones](https://github.com/learnsyslab/gym-pybullet-drones) - PyBullet-based Gymnasium environments for single- and multi-agent reinforcement learning of quadcopter control.
- [Robotarium Python Simulator](https://github.com/robotarium/robotarium_python_simulator) - Python simulator of the Robotarium multi-robot testbed for developing coordination algorithms before running them on hardware.
- [Stage](https://github.com/rtv/Stage) - 2.5D simulator for populations of mobile robots, usable standalone or as a C++ library.
- [WareMax](https://github.com/darg-labs/waremax) - Deterministic Rust simulator of a robotic mobile fulfilment warehouse in which a fleet of mobile robots carries inventory to pick stations, with Gymnasium environments and dispatching baselines (maintained by the list authors).

## Driving agent simulators

- [CARLA](https://github.com/carla-simulator/carla) - Open source simulator for autonomous driving research, with traffic managers for background vehicles and pedestrians and support for multiple controlled agents.
- [CommonRoad-io](https://github.com/CommonRoad/commonroad-io) - Python tool to read, write and visualise CommonRoad traffic scenarios used as motion-planning benchmarks.
- [GPUDrive](https://github.com/Emerge-Lab/gpudrive) - GPU-accelerated multi-agent driving simulator that runs scenarios from real driving datasets for reinforcement learning.
- [HighwayEnv](https://github.com/Farama-Foundation/HighwayEnv) - Collection of environments for tactical driving decisions such as highway driving, merging, roundabouts and parking.
- [LimSim](https://github.com/PJLab-ADG/LimSim) - Long-term interactive traffic simulator for urban road networks built on SUMO, with a LimSim++ branch for (multimodal) LLM driving agents.
- [MetaDrive](https://github.com/metadriverse/metadrive) - Lightweight driving simulator that composes procedurally generated or real-world scenarios with multiple traffic participants.
- [MetaUrban](https://github.com/metadriverse/metaurban) - Simulation platform for embodied agents in urban spaces, such as delivery robots and wheelchairs moving among pedestrians.
- [Nocturne](https://github.com/facebookresearch/nocturne) - 2D partially observed driving simulator for multi-agent coordination on real-world traffic scenarios (archived).
- [nuPlan devkit](https://github.com/motional/nuplan-devkit) - Development kit for the nuPlan planning benchmark, with closed-loop simulation against log-replay and reactive agents.
- [OpenCDA](https://github.com/ucla-mobility/OpenCDA) - Framework for prototyping cooperative driving automation under co-simulation of CARLA and SUMO (academic, non-commercial licence).
- [PufferDrive](https://github.com/Emerge-Lab/PufferDrive) - Driving simulator for training and testing reinforcement-learning driving policies, built with PufferLib.
- [ScenarioNet](https://github.com/metadriverse/scenarionet) - Tools for converting, managing and replaying traffic scenarios from several driving datasets in a unified format.
- [Scenic](https://github.com/Scenic-Foundation/Scenic) - Probabilistic programming language and compiler for describing scenarios and generating them in simulators such as CARLA.
- [SMARTS](https://github.com/huawei-noah/SMARTS) - Multi-agent reinforcement-learning platform for autonomous driving that focuses on realistic interaction with other road users.
- [TorchDriveSim](https://github.com/inverted-ai/torchdrivesim) - Differentiable, batched 2D driving simulator in PyTorch with heterogeneous agents such as vehicles, pedestrians and cyclists.
- [Waymax](https://github.com/waymo-research/waymax) - JAX simulator for multi-agent driving research that replays and controls agents from the Waymo Open Motion Dataset (non-commercial licence).

## Traffic and mobility simulators

- [A/B Street](https://github.com/a-b-street/abstreet) - Traffic simulation and transport planning game for editing streets in real cities and observing the effect on trips.
- [BEAM](https://github.com/LBNL-UCB-STI/beam) - Agent-based transport simulation built on MATSim, with multithreaded within-day simulation of interacting travellers and models of vehicle energy use.
- [CityFlow](https://github.com/cityflow-project/CityFlow) - Multi-agent reinforcement-learning environment for large-scale city traffic signal control.
- [Eclipse MOSAIC](https://github.com/eclipse-mosaic/mosaic) - Multi-domain co-simulation framework for connected and automated mobility, coupling traffic, network and application simulators.
- [Flow](https://github.com/flow-project/flow) - Framework for reinforcement learning in traffic control that connects learning libraries to SUMO and Aimsun.
- [MATSim](https://github.com/matsim-org/matsim-libs) - Java framework for large-scale agent-based transport simulation, in which each traveller follows and replans a daily activity plan.
- [MOSS](https://github.com/tsinghua-fib-lab/moss) - GPU-accelerated microscopic traffic simulator for large urban road networks.
- [RESCO](https://github.com/Pi-Star-Lab/RESCO) - Reinforcement-learning benchmarks for traffic signal control on real-world SUMO scenarios.
- [SUMO](https://github.com/eclipse-sumo/sumo) - Microscopic, continuous traffic simulator for large networks, including intermodal traffic with pedestrians and tools for scenario creation.
- [SUMO-RL](https://github.com/LucasAlegre/sumo-rl) - Reinforcement-learning environments for traffic signal control with SUMO, compatible with Gymnasium and PettingZoo.
- [traffic-simulation-de](https://github.com/movsim/traffic-simulation-de) - JavaScript microscopic traffic simulation that runs in the browser, with scenarios such as ring roads, on-ramps, roundabouts and roadworks.
- [UXsim](https://github.com/toruseo/UXsim) - Python network traffic flow simulator using macroscopic and mesoscopic models for city-scale scenarios.
- [Veins](https://github.com/sommer/veins) - Framework for vehicular network simulation that couples the OMNeT++ network simulator with SUMO road traffic.

## LLM-driven generative agents

- [AgentSociety](https://github.com/tsinghua-fib-lab/AgentSociety) - Frameworks for LLM-based agent simulation and social science experiments, whose first version simulates a city with mobility, economic and social activity.
- [AgentTorch](https://github.com/AgentTorch/AgentTorch) - PyTorch framework for differentiable, GPU-run simulations of large populations, with optional LLM-guided agent behaviour.
- [AI Town](https://github.com/a16z-infra/ai-town) - Deployable starter kit for a virtual town in which LLM-driven characters live, chat and socialise.
- [Concordia](https://github.com/google-deepmind/concordia) - Library for generative social simulation, in which a game master LLM mediates actions of agents in a shared world.
- [Generative Agents](https://github.com/joonspk-research/generative_agents) - Code for the Smallville sandbox, in which LLM agents with memory, reflection and planning carry out daily routines in a 2D town.
- [GPTeam](https://github.com/101dotxyz/GPTeam) - Multi-agent simulation in which LLM agents with memory and reflection communicate with one another across configurable locations.
- [Humanoid Agents](https://github.com/HumanoidAgents/HumanoidAgents) - Platform for generative agents whose behaviour also depends on basic needs, emotions and relationships.
- [Mesa-LLM](https://github.com/mesa/mesa-llm) - Extension of Mesa that adds LLM-based reasoning, memory and communication modules to agents.
- [Mindcraft](https://github.com/mindcraft-bots/mindcraft) - Framework for LLM-driven agents that play Minecraft through Mineflayer, including the MineCollab tasks for multi-agent collaboration.

## Trajectory datasets and analysis

- [OpenTraj](https://github.com/crowdbotp/OpenTraj) - Collection of human trajectory datasets with loaders and tools for comparing them on trajectory prediction.
- [PedPy](https://github.com/PedestrianDynamics/PedPy) - Python library for analysing pedestrian trajectories, computing measures such as density, speed and flow.
- [trajdata](https://github.com/NVlabs/trajdata) - Unified interface to many trajectory forecasting datasets for pedestrians and vehicles.
- [TrajNet++ Baselines](https://github.com/vita-epfl/trajnetplusplusbaselines) - Baselines and evaluation code for the TrajNet++ benchmark on human trajectory forecasting in crowds.
- [Waymo Open Dataset](https://github.com/waymo-research/waymo-open-dataset) - Code and tutorials for the Waymo Open Dataset, including the motion data and the Sim Agents challenge (dataset under non-commercial terms).

## Papers

- [Core Challenges of Social Robot Navigation: A Survey](https://arxiv.org/abs/2103.05668) - Survey of the open problems in social robot navigation and of how navigation among people is evaluated.
- [Crowd-Robot Interaction: Crowd-aware Robot Navigation with Attention-based Deep Reinforcement Learning](https://arxiv.org/abs/1809.08835) - Paper introducing CrowdNav and an attention-based value network for navigating among simulated pedestrians.
- [Emergent Tool Use From Multi-Agent Autocurricula](https://arxiv.org/abs/1909.07528) - Paper on hide-and-seek agents that learn to use tools through competition in a physics environment.
- [Generative Agents: Interactive Simulacra of Human Behavior](https://arxiv.org/abs/2304.03442) - Paper describing LLM agents with memory, reflection and planning that inhabit a simulated town.
- [GPUDrive: Data-driven, multi-agent driving simulation at 1 million FPS](https://arxiv.org/abs/2408.01584) - Paper describing the GPU-accelerated GPUDrive simulator and agents trained in it.
- [MAgent: A Many-Agent Reinforcement Learning Platform for Artificial Collective Intelligence](https://arxiv.org/abs/1712.00600) - Paper describing a grid-world platform for reinforcement learning with very large numbers of agents.
- [Multi-Agent Actor-Critic for Mixed Cooperative-Competitive Environments](https://arxiv.org/abs/1706.02275) - Paper introducing the MADDPG algorithm and the multi-agent particle environments.
- [Neural MMO: A Massively Multiagent Game Environment for Training and Evaluating Intelligent Agents](https://arxiv.org/abs/1903.00784) - Paper introducing the Neural MMO environment for large agent populations.
- [Nocturne: a scalable driving benchmark for bringing multi-agent learning one step closer to the real world](https://arxiv.org/abs/2206.09889) - Paper describing the Nocturne driving simulator and its multi-agent benchmark.
- [On the limits of agency in agent-based models](https://arxiv.org/abs/2409.10568) - Paper describing AgentTorch and the trade-off between LLM-driven agent behaviour and population scale.
- [Project Sid: Many-agent simulations toward AI civilization](https://arxiv.org/abs/2411.00114) - Technical report on simulations of 10 to over 1000 LLM-driven agents forming societies in Minecraft.
- [Scalable Evaluation of Multi-Agent Reinforcement Learning with Melting Pot](https://arxiv.org/abs/2107.06857) - Paper introducing Melting Pot and its evaluation of generalisation to new co-players.
- [SMACv2: An Improved Benchmark for Cooperative Multi-Agent Reinforcement Learning](https://arxiv.org/abs/2212.07489) - Paper introducing procedurally generated scenarios for the StarCraft multi-agent challenge.
- [Social Force Model for Pedestrian Dynamics](https://arxiv.org/abs/cond-mat/9805244) - Paper introducing the social force model that underlies many pedestrian simulators.
- [VMAS: A Vectorized Multi-Agent Simulator for Collective Robot Learning](https://arxiv.org/abs/2207.03530) - Paper describing the VMAS simulator and its multi-robot scenarios.

## Related lists

- [Awesome Interaction-Aware Trajectory Prediction](https://github.com/jiachenli94/Awesome-Interaction-Aware-Trajectory-Prediction) - Papers, datasets and code on trajectory prediction for pedestrians and vehicles.
- [Awesome LLM Social Simulation](https://github.com/Wanying-He/awesome-llm-social-simulation) - Papers on social simulation with large language model agents.
- [Awesome Social Navigation](https://github.com/ralyassi/awesome-social-navigation) - Resources and frameworks for socially aware robot navigation.
- [Awesome Traffic Simulation](https://github.com/zachytong/Awesome-Traffic-Simulation) - Papers on traffic agent and scene simulation and generation for autonomous driving.
- [Awesome Warehouse Simulation](https://github.com/darg-labs/awesome-warehouse-simulation) - Sibling list of warehouse simulators, multi-robot path finding, fleet control and optimisation tools.
- [MARL Papers](https://github.com/LantaoYu/MARL-Papers) - Paper list on multi-agent reinforcement learning.

## Disclosure

Entries marked "(maintained by the list authors)" are maintained by Darg Labs, which also maintains this list. They are held to the same inclusion criteria as every other entry and are not given priority in ordering.

## Contributing

Contributions are welcome. Please read the [contribution guidelines](CONTRIBUTING.md) first.

## License

To the extent possible under law, the contributors have waived all copyright and related rights to this list under [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/). Linked projects keep their own licences.
