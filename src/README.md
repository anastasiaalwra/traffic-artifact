# src Code Overview Tree

The work is separated by its **purpose**, and every finding that led to a new question:

```
src/
├── analysis/      the experiments, grouped into rounds that mirror the thesis
│   ├── round1_characterization/   §4  does a distinguishable signal exist?
│   ├── round2_classification/     §5  baseline accuracy + pilot size-split
│   ├── round3_evaluation/         §5  where does the accuracy come from?
│   └── round4_transferability/    §6  what transfers across hardware / stack?
├── setup/         one-off environment setup (models, system deps, requirements)
└── provenance/    the parameterized provenance generator
```

A script is written **once** and takes the CSV folder as an **argument**, so the same code runs on any dataset.

## Which script runs on which dataset

| No. Round |           Script                                     | Dataset                  | Thesis                            |
|-----------|------------------------------------------------------|--------------------------|-----------------------------------|
|     1     | `characterization_figures.py`                        | interleaved              | §4.1 verbosity / rate / IPT-CDF   |
|     1     | `ipt_poisson_check.py`                               | interleaved              | §4.2 sub-Poissonian timing        |
|     2     | `baseline_features.py`                               | interleaved (capinfos)   | §5.2 3-metadata baseline              |
|     2     | `test1_size_split.py`, `test2_features.py`           | **cumulative**           | §3.2 size-split sanity check      |
|     3     | `ablation_single.py`                                 | interleaved              | §5.3 feature ablation             |
|     3     | `test3_feature_importance_check.py`                  | interleaved              | §5.3 Gini / MDA / permutation     |
|     3     | `validation_summary.py`                              | interleaved              | §5 leakage + stability checks     |
|     3     | `complexity_figure.py`                               | interleaved (capinfos)   | §5.6 bias–variance curve          |
|     3     | `random_forest_tree_figure.py`                       | interleaved              | §5.3 depth-3 tree                 |
|     3     | `parser_fix.py`                                      | cumulative + interleaved | §5.4 parser table                 |
|     3     | `parser_artifact_plots.py`                           | interleaved              | §5.4 dominant token / parser bug  |
|     4     | `packet_size_decomposition.py`                       | interleaved              | §6.2 byte decomposition           |
|     4     | `evaluate_cross_machine.py`                          | **single** (A + B)       | §6.1 cross-machine                |
|     4     | `analyze_time_feature_from_cross_machine_check.py`   | **single** (A + B)       | §6.1 timing drop                  | 
|     4     | `evaluate_multi_hardware.py`                         | N runs (`<hw>_r<k>`)     | AWS plan E1–E8 (`plans/`)         |

> The §7 TLS classifier (`classify_tls.py`)  is in `datasets/dataset4_tls/`.


## How to run

Run each script **from inside its dataset folder** (paths are relative), passing the CSV folder and — for plots — an output folder:

```bash
# §5 evaluation, interleaved data
cd datasets/dataset3_interleaved
python3 ../../src/analysis/round3_evaluation/ablation_single.py csvs_interleaved/models
python3 ../../src/analysis/round3_evaluation/validation_summary.py csvs_interleaved/models plots_exploratory

# §3.2 pilot, cumulative data
cd datasets/dataset1_cumulative
python3 ../../src/analysis/round2_classification/test1_size_split.py csvs/models

# §6.1 cross-machine, single data (machine A + machine B)
cd datasets/dataset2_single_prompt
python3 ../../src/analysis/round4_transferability/evaluate_cross_machine.py csvs_single/models csvs_single_B/models
```

Scripts that read `capinfos` (`baseline_features.py`, `complexity_figure.py`) take the provenance CSV instead, e.g. `provenance_interleaved/capinfos_pcaps_interleaved.csv`.

## Outputs

- **Thesis figures** (PDF + PNG) → a `figures/` folder.
  Produced by `characterization_figures.py`, `ipt_poisson_check.py`, `complexity_figure.py`, `random_forest_tree_figure.py`, `packet_size_decomposition.py`.
- **Exploratory / check plots** → a `plots_exploratory/` folder (not in the thesis). Produced by `validation_summary.py`, `test3_feature_importance_check.py`, `parser_artifact_plots.py`.

## setup/

```bash
bash src/setup/system_dependencies.sh      # tshark, ollama, system packages
pip install -r src/setup/requirements.txt  # python deps
bash src/setup/pull_models.sh              # pull the six SLMs into Ollama
```

## provenance/

`collect_provenance.sh` is the single, parameterized generator. Run it from inside a dataset folder, passing the output name and the csv/pcap folders plus that dataset's `experiment_params.md`:

```bash
cd datasets/dataset3_interleaved
bash ../../src/provenance/collect_provenance.sh 100 provenance_interleaved csvs_interleaved/models pcaps_interleaved/slms experiment_params.md
```
