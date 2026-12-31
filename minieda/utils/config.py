from dataclasses import dataclass

@dataclass
class Config:
    """Stores program-wide configuration settings adjustable via the terminal menu."""

    # Preprocessing
    category_limit: int = 15

    # stats, plots
    round_num: int = 3

    # Plots Helper
    num_cols: int = 3
    raw_width: float = 6.0
    raw_height: float = 5.0

    # Distribution (histogram)
    bars_width: int = 5
    skew_threshold: float = 0.05

    # Distribution (boxplot)
    tick_step: int = 10

settings = Config()
