# GitHub User Activity CLI

<https://roadmap.sh/projects/github-user-activity>

A lightweight Command Line Interface (CLI) tool built with Python to fetch and summarize recent activity for any public GitHub user.

## 🚀 Features

* **User Lookup:** Fetches the latest public events for a specific GitHub username.
* **Activity Summary:** Aggregates events by repository and event type (e.g., Pushes, Issue Comments, Stars).
* **Error Handling:** Gracefully informs the user if a GitHub username is invalid.

## 🛠️ Installation

1. **Clone or download** this repository.
2. **Install the required dependencies** using pip:

```bash
pip install requests typer
```

## 💻 Usage

Run the script from your terminal using Python. The tool uses typer to handle command-line arguments.

**Syntax:**

```bash
python main.py get-user-data [USERNAME]
```

**Example:** To fetch data for the user `kamranahmedse`:

```bash
python main.py get-user-data kamranahmedse
```

## 📄 Example Output

When running the command successfully, you will see an output summarizing the user's recent actions per repository:

```
Output:
 -Did IssueCommentEvent in kamranahmedse/driver.js 1 times
 -Did IssuesEvent in kamranahmedse/driver.js 1 times
 -Did PushEvent in kamranahmedse/timelang 25 times
 -Did CreateEvent in kamranahmedse/claude-queue 1 times
```

If the username is invalid:

```
invalid-user-name is not valid github username
```
