#!/usr/bin/env python3
"""
Gas Prices vs Unemployment Driving Analysis

Main entry point for running economic relationship analysis.
"""

import argparse
import logging
from pathlib import Path

import numpy as np
import pandas as pd
import yaml

from src.core import analyze_correlation, plot_economic_relationship, prepare_economic_data

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def load_config(config_path: Path | None = None) -> dict:
    """Load configuration from YAML file."""
    if config_path is None:
        config_path = Path(__file__).parent / "config.yaml"

    with open(config_path) as f:
        return yaml.safe_load(f)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Gas Prices vs Unemployment Driving Analysis"
    )
    parser.add_argument("--config", type=Path, default=None, help="Path to config file")
    parser.add_argument(
        "--data-path", type=Path, default=None, help="Path to data file"
    )
    parser.add_argument(
        "--output-dir", type=Path, default=None, help="Output directory"
    )
    return parser.parse_args()


def resolve_output_dir(args: argparse.Namespace, config: dict) -> Path:
    if args.output_dir:
        return Path(args.output_dir)
    return Path(config["output"]["figures_dir"])


def clean_numeric(series: pd.Series) -> pd.Series:
    return pd.to_numeric(
        series.astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.replace("%", "", regex=False),
        errors="coerce",
    )


def resolve_data_path(args: argparse.Namespace, config: dict) -> Path:
    if args.data_path:
        return Path(args.data_path)
    source = config["data"].get("source")
    if not source:
        raise ValueError("No data source specified")
    path = Path(source)
    if not path.is_absolute():
        path = Path(__file__).parent / path
    return path


def load_bts_data(path: Path, config: dict) -> pd.DataFrame:
    df = pd.read_csv(path, skiprows=1)
    gas_raw = "Highway Fuel Price - Regular Gasoline"
    unemp_raw = "Unemployment Rate - Seasonally Adjusted"
    required = ["Date", gas_raw, unemp_raw]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Required columns not found: {missing}")

    data_cfg = config["data"]
    out = df[required].copy()
    out.columns = ["Date", data_cfg["gas_column"], data_cfg["unemployment_column"]]
    out["Date"] = pd.to_datetime(
        out["Date"], format="%m/%d/%Y %I:%M:%S %p", errors="coerce"
    )
    out[data_cfg["gas_column"]] = clean_numeric(out[data_cfg["gas_column"]])
    out[data_cfg["unemployment_column"]] = (
        clean_numeric(out[data_cfg["unemployment_column"]]) * 100
    )
    out = out.dropna(subset=["Date"])
    start = pd.to_datetime(data_cfg.get("start_date", "2018-01-01"))
    end = pd.to_datetime(data_cfg.get("end_date", "2025-12-31"))
    out = out[(out["Date"] >= start) & (out["Date"] <= end)]
    out = out.dropna().reset_index(drop=True)
    logging.info(f"Loaded {len(out)} observations from {path}")
    logging.info(f"Date range: {out['Date'].min()} to {out['Date'].max()}")
    return out


def generate_synthetic_data(config: dict) -> pd.DataFrame:
    data_cfg = config["data"]
    np.random.seed(data_cfg["seed"])
    gas_prices = np.random.normal(3.5, 0.5, data_cfg["n_periods"])
    unemployment = (
        5.0
        + 0.5 * gas_prices
        + np.random.normal(0, 0.3, data_cfg["n_periods"])
    )
    return pd.DataFrame(
        {
            data_cfg["gas_column"]: gas_prices,
            data_cfg["unemployment_column"]: unemployment,
        }
    )


def load_data(args: argparse.Namespace, config: dict) -> pd.DataFrame:
    if config["data"].get("generate_synthetic"):
        return generate_synthetic_data(config)
    path = resolve_data_path(args, config)
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {path}")
    return load_bts_data(path, config)


def log_results(results: dict, config: dict) -> None:
    logging.info("Economic Analysis Results:")
    logging.info(f"Correlation: {results['correlation']:.4f}")
    logging.info(f"R² Score: {results['r2']:.4f}")
    logging.info(f"Slope: {results['slope']:.4f}")
    threshold = config["analysis"]["correlation_threshold"]
    if abs(results["correlation"]) > threshold:
        direction = "positive" if results["correlation"] > 0 else "negative"
        logging.info(f"✓ Significant {direction} correlation detected")


def run_analysis(df: pd.DataFrame, config: dict, output_dir: Path) -> None:
    logging.info("Preparing economic data...")
    gas, unemployment = prepare_economic_data(
        df, config["data"]["gas_column"], config["data"]["unemployment_column"]
    )
    logging.info("Analyzing correlation...")
    results = analyze_correlation(gas, unemployment)
    log_results(results, config)
    plot_economic_relationship(
        gas,
        unemployment,
        "Gas Prices vs Unemployment Rate",
        output_dir / "economic_relationship.png",
        plot=True,
    )
    logging.info(f"Analysis complete. Figures saved to {output_dir}")


def main() -> None:
    args = parse_args()
    config = load_config(args.config)
    output_dir = resolve_output_dir(args, config)
    output_dir.mkdir(exist_ok=True)
    run_analysis(load_data(args, config), config, output_dir)


if __name__ == "__main__":
    main()
