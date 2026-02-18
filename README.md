# Task Tracker CLI

A simple command-line interface (CLI) application to track and manage your tasks.
Project Link[Task Tracker](https://roadmap.sh/projects/task-tracker) by roadmap.sh.

## Features

- **Add** new tasks.
- **Update** and **Delete** tasks.
- **Mark** tasks as _todo_, _in-progress_, or _done_.
- **List** all tasks or filter by status.
- **Persist** data automatically using a JSON file (`tasks.json`).

## Prerequisites

- Python 3.x

## Installation

1. Clone this repository or download the source code.
2. Open your terminal/command prompt.
3. Navigate to the project directory.

## Usage

Run the application using the following commands:

```bash
# Add a new task
python main.py add "Buy groceries"

# Update a task (ID required)
python main.py update 1 "Buy groceries and cook dinner"

# Delete a task (ID required)
python main.py delete 1

# Change status of a task
python main.py mark-in-progress 1
python main.py mark-done 1

# List all tasks
python main.py list

# List tasks by status
python main.py list done
python main.py list todo
python main.py list in-progress