"""
models.py - single source of truth for the model list and the (exploratory)
category groupings used across the project.

Exposes:
  MODELS       : canonical list of the six SLMs (import this everywhere)
  slm_models   : alias of MODELS (older scripts import this name)
  categories   : exploratory groupings; only the reasoning split is
                 non-degenerate (see thesis Appendix)
"""

# Canonical model list - the single source of truth.
MODELS = [
    "falcon3:1b",
    "granite3.1-moe:1b",
    "deepseek-r1:1.5b",
    "tinyllama",
    "gemma2:2b",
    "qwen:1.8b",
]

# Backward-compatible alias (older scripts use `models.slm_models`).
slm_models = MODELS

# Exploratory category groupings. Only reasoning / non-reasoning is
# non-degenerate in our set; the rest were explored on the pilot capture
# and are reported only in the Appendix.
categories = {
    "size":           {"small": [], "medium": [], "large": []},
    "geolocation":    {"chinese": [], "non-chinese": []},
    "open_vs_closed": {"open": [], "closed": []},
    "reasoning":      {"reasoning": ["deepseek-r1:1.5b"],
                       "non-reasoning": ["granite3.1-moe:1b", "falcon3:1b",
                                         "tinyllama", "gemma2:2b", "qwen:1.8b"]},
    "local_vs_cloud": {"local": [], "cloud": []},
}


def count_models_per_category(categories):
    """Return {category: {subcategory: number_of_models}}."""
    counts = {}
    for category, subcats in categories.items():
        counts[category] = {sub: len(m) for sub, m in subcats.items()}
    return counts


n_of_models_per_category = count_models_per_category(categories)