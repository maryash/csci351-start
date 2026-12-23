# My home in CSCI 351

Everything I make in this course lives here, from the first week to the last. The whole story is in [How this course works](https://maryash.github.io/351/materials/how_it_works.html).

| Folder or file | What it holds |
|---|---|
| `week1`, `week3`, ... | The studio. `uv run get_week.py 3` brings week 3. |
| `exercise_1` to `exercise_6` | One folder for each weekly exercise |
| `project` | One program that grows all semester: files, then a database, then a server |
| `log.md` | What the assistants did, and what I did about it. One line on the same day. |
| `check_setup.py` | Tells me whether my laptop is ready |

Every program starts with `uv run`: `uv run hello.py`, `uv run pytest`. The files `pyproject.toml` and `uv.lock` tell uv what to bring; `AGENTS.md` tells the assistant the same.

## Every time I stop working

Three lines, one after another, in the terminal of VS Code:

```
git add .
```

```
git commit -m "What I did, in a few words"
```

```
git push
```

## Never in here

Passwords and keys. Real names of clients. Anybody's private data.
