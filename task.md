I want to create a simple CLI application that would go through current directory and add python code applications to Chroma DB hosted via HTTP.

Application should then serve to agents via CLI or MCP, and should help Agents to find how similar code was written in other projects.

- write a todos and then do


some notes:
- use config folder via $XDG_CONFIG_HOME/.cdinj
    - use sqlite or yaml to store needed configuration
- use different modules for diferent application logic
    - think about this and divide it to separatate logic and then plan what modules should be created.
    - think about needed abstract classes with minimal responsibilities.
    - after you would create a plan, please review it and try to improve.
- use uv as primary package manager.
    - `uv add <package-name>` to add
    - use pyproject to define entrypoint script of the application
- use HTTP mode of Chroma
- write down a docker compose file for this project with Chroma.
- with code also chroma should contain separate log of commits of git, so agents could then try to find interested commits.
- use strong type-hints, validate it by mypy regularly, while you writing code.
- avoid obvious and unnecessary commments, leave only docstrings for the public functions and complex code parts.

