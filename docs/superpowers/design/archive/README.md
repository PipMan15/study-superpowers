# Archive — design intermediates

These files were the one-time HTML mocks the FigCraft pages were extracted from,
plus the scripts that generated them. They are kept for reference only.

| File | What it was |
|---|---|
| `study-pet-roadmap.mock.html` | mock for FigCraft page 1 "Roadmap" (sprint board) |
| `study-pet-sprintflow.mock.html` | mock for FigCraft page 2 "Sprint Flow" |
| `study-pet-taskguide.mock.html` | mock for FigCraft page 3 "Task Guide" |
| `build-roadmap-mock.py` | generator for the Roadmap mock |
| `build-sprintflow-html.py` | generator for the Sprint Flow mock |
| `build-taskguide-html.py` | generator for the Task Guide mock |

Active files live one level up in `docs/superpowers/design/`:
`study-pet-roadmap.figcraft` (3 pages), `study-pet-roadmap.html` (working
tracker), `build-roadmap-html.py` + `guides.py` (tracker builder and task
guides), and the `*.preview.png` exports.

To rebuild a FigCraft page you would edit the mock here, re-extract its DOM
(1440 wide, viewport taller than the content), and add the page with
`figcraft-cli run` — see the `study-pet-roadmap` skill.
