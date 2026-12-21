# Contributing

Ideas, bug reports, new props and new stories are all welcome. For anything large, open an issue first.

## Good places to start

- **A prop.** Each one is a short function in `onerule/moves.py` (see `prop_hat`), plus a line in `PROPS`.
- **An example story.** Add `examples/<name>/sheet.json`. It must be your own story.
- **An action.** Add a pose in `onerule/rig.py` and an entry in `ACTIONS`. Bones must keep their length; the tests check it.
- **Another system.** The project has only been tested on Linux. Reports from macOS and Windows help a lot.

## Before a pull request

```bash
.venv/bin/python -m unittest discover tests
.venv/bin/python -m onerule check examples/<name>/sheet.json
```

If the change affects the picture, attach a before and after made with `onerule frames`.

## What we cannot accept

- Stories, characters, voices or looks copied from another channel or creator.
- Music, sound effects, 3D models or motion capture without a license that allows redistribution.
- Recognizable real people, or anything sexual involving minors.

By contributing you agree to license your work under the MIT License.
