# Task-Tracker: CLI TODO App

## 📖 Description

[**Task-Tracker**](https://roadmap.sh/projects/task-tracker) is a lightweight command-line interface (CLI) built with Python and [Rich](https://github.com) to track and manage your daily tasks directly from the terminal. It handles local filesystem storage, user inputs, and clean terminal formatting.

---

## ✨ Features

- **Add a Task** → Create tasks with descriptions. Each task gets a unique ID and a default `pending` status.
- **Update a Task** → Modify the description of an existing task.
- **Mark as In-Progress** → Quickly change a task’s status to `in-progress`.
- **Mark as Done** → Quickly change a task’s status to `done`.
- **Delete a Task** → Remove tasks by their ID.
- **List Tasks** → Display all tasks in a formatted table or filter them by status: `pending`, `in-progress`, or `done`.

## ⚡ Installation

### Option 1: Install globally with `uv` (Recommended)

You can install `task-tracker` as a global CLI tool directly from GitHub:

```bash
uv tool install git+https://github.com/6GinT0/Task-Tracker.git
```

*(Alternatively, using `pip`: `pip install git+https://github.com/6GinT0/Task-Tracker.git`)*

### Option 2: Local development

1. Clone the repository:
   ```bash
   git clone https://github.com/6GinT0/Task-Tracker.git
   cd Task-Tracker
   ```

2. Sync dependencies with `uv`:
   ```bash
   uv sync
   ```

## 🚀 Usage

If installed globally, run `task-tracker` directly (or prefix with `uv run` during local development):

```bash
$ task-tracker add [-h] description

$ task-tracker update [-h] task_id description

$ task-tracker delete [-h] task_id

$ task-tracker mark-done [-h] task_id

$ task-tracker mark-in-progress [-h] task_id

$ task-tracker list [-h] [{pending,in-progress,done}]
```

### Examples

```bash
$ task-tracker add "Finish Python CLI project"

$ task-tracker list pending

$ task-tracker update 1 "Finish and publish Python CLI project"

$ task-tracker delete 1
```

## 🛠️ Development

This project uses `ruff` for linting and formatting:

```bash
uv run ruff check .
uv run ruff format .
```

## 📜 License

This project is licensed under the **MIT License**.
You are free to use, modify, and distribute it.
