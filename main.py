import requests
import typer

app = typer.Typer()


@app.command()
def get_user_data(username: str):
    url = f"https://api.github.com/users/{username}/events"
    actions = requests.get(url=url)
    if int(actions.status_code) == 200:
        actions = actions.json()
        repos = {}

        for action in actions:
            repo = action["repo"]["name"]
            if repo not in repos:
                repos[repo] = {}
            if action["type"] not in repos[repo]:
                repos[repo][action["type"]] = 0
            repos[repo][action["type"]] += 1

        print("Output:")
        for repo in repos:
            for action in repos[repo]:
                print(f" -Did {action} in {repo} {repos[repo][action]} times")
    else:
        print(f"{username} is not valid github username")


if __name__ == "__main__":
    app()
