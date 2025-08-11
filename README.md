# P1: Modular Code Execution System for DSA Problem Solving

## Overview

This project provides a modular system for solving **Data Structures & Algorithms (DSA)** problems.  
It leverages two main agents:

- **Problem Solver Agent**: Specialized in solving DSA problems and generating testable code.
- **Code Executor Agent**: Responsible for safely running code, providing execution results, and saving solutions.

The system supports **Docker-based execution** for reproducible and isolated environments.

---

## Project Structure

P1/
├── agents/
│   ├── __pycache__/
│   ├── code_executor_agent.py
│   └── problem_solver.py
├── config/
│   ├── __pycache__/
│   ├── constant.py
│   ├── docker_executor.py
│   ├── docker_utils.py
│   └── settings.py
├── team/
│   ├── __pycache__/
│   └── dsa_team.py
├── temp/
├── app.py
├── main.py
├── requirements.txt
├── .gitignore
├── .env
├── venv/


### Modular Structure

- **agents/**  
  - `problem_solver.py`: Generates, tests, and formats code for DSA problems using the defined system prompt.  
  - `code_executor_agent.py`: Safely executes code and provides output.

- **config/**  
  - `docker_executor.py` / `docker_utils.py`: Handles Docker-based execution for security.  
  - `constant.py`, `settings.py`: Store global configurations.

- **team/**  
  - `dsa_team.py`: Coordinates team workflow for solving tasks.

- **temp/**  
  - Stores intermediate or temporary execution results.

- **app.py** / **main.py**  
  - Project entry points that coordinate between agents.

---

## Features

- Accepts DSA tasks as input.
- Automatically plans and generates Python solutions with **at least 3 test cases**.
- Executes solutions in a **secure, isolated Docker container**.
- Reviews results and iterates until correct.
- Saves final solution to `solution.py`.

---

## How to Run


### 2. Install Dependencies

Make sure Python **3.8+** and pip are installed:


### 3. Install & Setup Docker

The project requires Docker for isolated code execution.  

- [Install Docker](https://docs.docker.com/get-docker/)  
- Verify installation:

### 4. Configure Environment Variables

Edit the `.env` file if you need to override defaults (e.g., Docker settings, API tokens).

### 5. Run the Project

streamlit run app.py