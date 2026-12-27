# Contributing to FlowerSense

Welcome to the **flower species classification** project. A ruler gives four measurements for an iris specimen. Find which labelled flowers are closest to it and see how a vote among five neighbours turns measurements into a species name. We welcome code, analysis, design, documentation and testing across topics and projects. **Your pull request is your submission.**

[Project guide](README.md) · [Dataset notes](data/DATASET.md) · [Notebook](notebooks/FlowerSense.ipynb)

## Development environment

Fork the [domain repository](https://github.com/jitacm/15-days-dev-artificial-intelligence) with GitHub's Fork button. Replace YOUR-USERNAME with your account name.

```bash
git clone https://github.com/YOUR-USERNAME/15-days-dev-artificial-intelligence.git
cd 15-days-dev-artificial-intelligence/FlowerSense
git remote add upstream https://github.com/jitacm/15-days-dev-artificial-intelligence.git
git switch -c feature/flowersense-confusion-matrix
```

Use a lowercase branch prefix such as `feature/`, `fix/`, `docs/` or `test/`, then the project name and a short hyphenated description. The example branch illustrates the naming pattern.

Use Python 3.10 or later. Create the environment with `python -m venv .venv` (or `python3 -m venv .venv` on Linux or macOS).

| Shell | Activate |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |
| Windows Command Prompt | `.venv\Scripts\activate.bat` |
| Linux or macOS | `source .venv/bin/activate` |

```bash
python -m pip install -r requirements.txt
```

## Understand the baseline

Start with `python main.py` and the [worked example](README.md#example-input-and-output). Open `python -m notebook notebooks/FlowerSense.ipynb` to see petal length versus width.

| Change | Start here | Keep in mind |
|---|---|---|
| Data | `src/load_data.py` | Four measurements in cm feed the model. |
| Training | `src/train.py` | K-nearest neighbors uses 120 training records. |
| Prediction | `src/predict.py` | Keep input order consistent between the notebook and terminal. |
| User interaction | `main.py` | Supply sepal length, sepal width, petal length and petal width in centimetres, in that order. |

## Contribution opportunities

These are proposed changes. The paths are suggestions, including new test files. Each acceptance check describes an observable outcome to include in review.

### Beginner

| Area | Proposal and expected functionality | Suggested files | Acceptance criteria |
|---|---|---|---|
| Data preprocessing | **Measurement audit** — Flag missing or nonpositive petal and sepal dimensions. | `src/load_data.py` | The audit lists row and field for a negative width. |
| Exploratory data analysis | **Species ranges** — Compare minimum and maximum petal length per species. | `notebooks/FlowerSense.ipynb` | The three ranges include every labelled flower. |
| Data visualization | **Species counts** — Draw a labelled count chart for the dataset. | `notebooks/FlowerSense.ipynb` | All three bars show 50 observations. |
| User interface | **Centimetre prompts** — Explain the expected units and recover from invalid entries. | `main.py` | A blank petal length can be corrected in place. |
| Testing | **Species label tests** — Check the species names returned for known fixtures. | `tests/test_flowersense.py` | The result belongs to the documented three labels. |
| Documentation | **Measuring guide** — Describe how to distinguish petal from sepal dimensions. | `README.md` | A labelled example maps four readings to four prompts. |
| Code quality | **Input schema** — Generate flower prompts from the measurement names. | `main.py` | Column order matches the predictor after a rename. |
| Exploratory data analysis | **Repeated flowers** — Count identical measurements with their species labels. | `notebooks/FlowerSense.ipynb` | The original sample count stays intact. |

### Intermediate

| Area | Proposal and expected functionality | Suggested files | Acceptance criteria |
|---|---|---|---|
| Data preprocessing | **Standardisation** — Compare KNN with a training-fitted standard scaler. | `src/train.py` | The scaler mean matches the training rows only. |
| Data preprocessing | **Range normalisation** — Rescale measured dimensions using training minima and maxima. | `src/train.py` | An extreme test value does not change training bounds. |
| Feature engineering | **Petal ratio** — Add a length-to-width feature with a zero guard. | `src/train.py` | A petal of length four and width two gives two. |
| Feature engineering | **Sepal footprint** — Compare a length times width proxy against raw features. | `src/train.py` | The new column uses square centimetres and no label data. |
| Data visualization | **Pairwise plots** — Show the four measurements in a species-coloured grid. | `notebooks/FlowerSense.ipynb` | All panels use consistent species colours. |
| Data visualization | **Class confusion** — Show actual versus predicted iris labels in a matrix. | `notebooks/FlowerSense.ipynb` | The matrix totals the holdout size with named axes. |
| Machine learning | **Class metrics** — Report precision and recall for each species. | `src/train.py` | Support counts add up to the test size. |
| Machine learning | **Neighbour votes** — Show the fraction of neighbours supporting the prediction. | `src/train.py` | Four votes out of five display as 80 percent vote share. |
| User interface | **Species cards** — Show a short sourced description for the predicted flower. | `main.py` | All three labels resolve to an entry and source. |
| User interface | **Measurement import** — Read specimen measurements by column name. | `main.py` | Shuffling CSV columns does not change results. |
| Testing | **Distance fixtures** — Use tiny known examples to check nearest-neighbour decisions. | `tests/test_flowersense.py` | The vote changes when a majority crosses the boundary. |
| Performance | **Neighbour lookup benchmark** — Compare brute force and tree lookup times. | `src/train.py` | Report training size and explain any tied-distance differences. |
| Code quality | **Prediction record** — Keep optional session results with units and labels. | `main.py` | Two entries retain independent measurement values. |

### Advanced

| Area | Proposal and expected functionality | Suggested files | Acceptance criteria |
|---|---|---|---|
| Machine learning | **Neighbour tuning** — Choose k using stratified training folds. | `src/train.py` | Each candidate has recorded scores before holdout use. |
| Machine learning | **Decision boundaries** — Compare a seeded decision tree on the same flower split. | `src/train.py` | Both estimators report metrics for identical specimens. |
| Machine learning | **Logistic baseline** — Fit scaled multiclass logistic regression. | `src/train.py` | The preprocessing and classifier are fit inside each training fold. |
| User interface | **Interactive measurement plot** — Let a viewer move a specimen point in a Matplotlib plot. | `main.py` | Changing coordinates updates the label with other dimensions held fixed. |

## Coding and documentation standards

- Follow [PEP 8](https://peps.python.org/pep-0008/). Use four spaces, descriptive snake_case names and short functions. Document measurement units, shapes and return types where they matter.
- Separate file reading, estimator fitting and user interaction. Keep code paths relative to the project. Use CPU-friendly Python tools and document new dependencies.
- Explain the reason for a transformation. Update the example when a prompt or output changes. Use relative Markdown links, descriptive plot labels and text alternatives for visuals.
- Keep experiments reproducible from a fresh notebook kernel. Remove stale outputs, private paths and scratch cells before review.

## Dataset handling and machine learning

[Iris](https://archive.ics.uci.edu/dataset/53/iris) · R. A. Fisher, UCI Machine Learning Repository, via scikit-learn · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Preserve the original CSV. Document attribution, permission, schema changes and transformations for additional data. Use `data/processed/` for derived files. Never commit sensitive examples or local environments.

Keep species names out of distances and preserve the measurement order. Split before fitting preprocessing. Use seed 42 for the baseline and record any other seeds. Select parameters on training folds, then evaluate on untouched rows. Compare against **Accuracy: 100.00%** on the same 30 test rows. Explain differences in data, metric and runtime even when performance falls. 

## Testing requirements

1. Run `python main.py` with the [example input](README.md#example-input-and-output). Record the interpreter and library versions.
2. Enter a nonnumeric width. The terminal should report the conversion problem.
3. Exercise the acceptance criteria for your changes, including boundary cases. For new standard-library tests run `python -m unittest discover -s tests` once your tests directory exists.
4. Run all notebook cells from a fresh kernel. Confirm that the estimate or label and metric follow the same logic as the terminal.
5. Run `git diff --check` and inspect `git status --short`. Exclude generated model files, caches and environment paths.

## Commits and pull requests

Stage relevant paths with `git add`, inspect `git diff --cached` and use descriptive messages. Examples include `feat(flowersense): add confusion matrix` and `docs(flowersense): explain accuracy`.

Push with `git push -u origin HEAD`. Open a pull request from your fork to the upstream default branch. Mention FlowerSense in the title and link related issues. Explain the behaviour before and after the change. Respond to review comments with commits on the same branch.

### Pull request template

```markdown
## FlowerSense changes
What changed and why?

## Related issues
Links and context

## Verification
Commands, sample input, expected and observed results

## Data and evaluation
Source permissions, split, metric, seed and any limitations
```

### Review checklist

- [ ] The affected terminal flow or notebook runs from a clean environment.
- [ ] Acceptance checks include evidence and a relevant edge case.
- [ ] The raw table is intact and any new data has attribution.
- [ ] Training and evaluation stay separate.
- [ ] Documentation and dependencies reflect the change.
- [ ] The diff contains no secrets, local caches or trained artifacts.

## Issue reporting

Search [existing issues](https://github.com/jitacm/15-days-dev-artificial-intelligence/issues) for related work and add context where useful. Include the project name in the title. Use public, reproducible examples. Compare petal widths across species and check whether repeated rows represent distinct specimens.

### Bug report template

```markdown
## FlowerSense symptom
## Environment and package versions
## Steps and minimal input
## Expected output
## Actual output and relevant error text
## Impact on species prediction or evaluation
```

### Feature request template

```markdown
## User need
## Proposed behaviour and example
## Affected files or data
## How to verify the change
## Trade-offs and alternatives
```

## Community guidelines

Welcome new contributors and explain technical feedback with examples. Credit previous work, discuss evidence respectfully and protect personal information. Contributions across multiple features and projects are welcome.
