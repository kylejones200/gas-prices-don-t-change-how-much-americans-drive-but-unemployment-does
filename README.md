# Gas Prices vs Unemployment Driving Analysis

Published: yes
Medium: [https://medium.com/@kyle-t-jones/gas-prices-dont-change-how-much-americans-drive-but-unemployment-does-9157d0fd32ad](https://medium.com/@kyle-t-jones/gas-prices-dont-change-how-much-americans-drive-but-unemployment-does-9157d0fd32ad)


This project analyzes the relationship between gas prices and unemployment rates.

## Business context

It sounds reasonable. If something costs more, people should consume less of it. That's basic economics. But reality often ignores our models. We wanted to test this assumption using data --- specifically, whether gas prices actually reduce how much Americans drive.

To answer that, we pulled the Monthly Transportation Statistics dataset from the U.S. Bureau of Transportation Statistics. It covers decades of transportation behavior: how many miles Americans drive, how much gas costs, and broader economic conditions like unemployment. With this, we could build a time series model that doesn't rely on theory or assumption --- just what the data says.

We started with a direct question: *Does the price of gas affect how much people drive?*

## Project Structure

```
.
├── README.md           # This file
├── main.py            # Main entry point
├── config.yaml        # Configuration file
├── requirements.txt   # Python dependencies
├── src/               # Core functions
│   ├── core.py        # Economic analysis functions
│   └── plotting.py    # Tufte-style plotting utilities
├── tests/             # Unit tests
├── data/              # Data files
└── images/            # Generated plots and figures
```

## Configuration

Edit `config.yaml` to customize:
- Data source or synthetic generation
- Column names
- Correlation threshold
- Output settings

## Analysis

This analysis examines:
- Correlation between gas prices and unemployment
- Linear relationship modeling
- Economic trend identification
- Policy implications

## Caveats

- By default, generates synthetic economic data.
- Correlation does not imply causation.
- Economic relationships vary by region and time period.

## Disclaimer

Educational/demo code only. Not financial, safety, or engineering advice. Use at your own risk. Verify results independently before any production or operational use.

## License

MIT — see [LICENSE](LICENSE).