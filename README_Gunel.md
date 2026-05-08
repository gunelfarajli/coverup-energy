### Running CoverUp with energy modifications

# This artefact summarizes the changed made to the original coverup-eval repository and the instructions for replication.

- Setup the original repository with the submodule for CODAMOSA and the dataset projects stored in codamosa/replication directory.

- Load the base Docker image (only needed once):
```bash
    bunzip2 docker/coverup-runner.tar.bz2
    docker load < docker/coverup-runner.tar
```

- Follow the instructions for setting up CoverUp's evaluation on a new configuration and set the model to gpt-4o-mini.

```bash
    echo 'COVERUP_ARGS="--model gpt-4o-mini --max-time 60 --disable-polluting"' > config/gpt4o-mini.sh
```

- Create emissions directory.

```bash
    mkdir -p emissions
```

- Remove any existing gpt4o-mini output to avoid skipping modules:
```bash
    rm -rf output/cm.gpt4o-mini/*
    rm -f emissions/energy_breakdown.csv emissions/energy_breakdown_total.csv
```

- Then build the extended image.

```bash
    docker build -t coverup-runner-energy -f Dockerfile.energy .

```

- Edit the cm_modules.csv located at `coverup-eval/codamosa/replication/test-apps/cm_modules.csv` with the `coverup-eval/dataset/selected_50_modules.csv`.

```bash
    python3 scripts/eval_coverup.py --config gpt4o-mini > coverup-gpt4o-mini.log 2>&1 &
```

- To observe output 
```bash
    tail -f coverup-gpt4o-mini.log
```

- The test outputs can be found at `coverup-eval/output/cm.gpt4o-mini` directory and the emissions data at `coverup-eval/emissions`.

# All the edited/added files for the experiment are listed below:
- `config/common.sh` The API key is removed for submission.
- `config/gpt4o-mini.sh` Configuration of gpt4o-mini.
- `coverup-eval/requirements.txt` Added energy libraries.
- `coverup-eval/coverup/src/coverup/coverup.py` Added energy measurements.
- `coverup-eval/coverup/src/coverup/llm.py` Added energy measurements.
- `coverup-eval/scripts/eval_coverup.py` Emissions directory fix and coverup energy image in docker.
- `coverup-eval/dataset/selected_50_modules.csv` Modules used for the evaluation.
- `coverup-eval/emissions` Stores all the energy measurement outputs.
- `coverup-eval/emissions/recompute_co2_fp.py` Used to aggregate/compute data from CSV files.
- `coverup-eval/output/cm.gpt4o-mini` All the tests produced by coverup for the experiment.
- `coverup-eval/Dockerfile.energy` Extends base coverup-runner image.

> [!NOTE]
> All the other unlisted files created on top of the original coverup-eval repo were due to the setup process of the tool and testing for run behaviour. Ignore them.
