import sys
from importlib.metadata import version, PackageNotFoundError


def is_virtual_env() -> bool:
    return sys.prefix != sys.base_prefix


def usage_of_venv_instructions() -> None:
    print("ERROR: Please run this program in a virtal environment.\n")
    print("Option One: Standard Python (venv)")
    print("python3 -m venv .venv")
    print("source .venv/bin/activate\n")
    print("Option Two: uv")
    print("uv venv .venv")
    print("source .venv/bin/activate\n")
    print("After activation, run this program again.")


def module_checker():
    required_packages = {
        "pandas":     "Data manipulation ready",
        "numpy":      "Numerical computing ready",
        "matplotlib": "Visualization ready",
        "requests":   "Network access ready",
    }
    missing_packages = []

    for package, description in required_packages.items():
        try:
            v = version(package)
            print(f"[OK]  {package} ({v}) - {description}")
        except PackageNotFoundError:
            print(f"[FAIL] {package} is missing")
            missing_packages.append(package)

    if missing_packages:
        missing_str = ", ".join(missing_packages)
        print(f"\nError: Missing required dependencies: {missing_str}\n")
        print("Please install them using one of the following methods:")
        print("Using Pip: pip install -r requirements.txt")
        print("Using Poetry: poetry install\n")
        sys.exit(1)


def api_request_handler(url: str) -> "pd.DataFrame":
    my_headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    api_quest = requests.get(url, headers=my_headers)
    data = api_quest.json()
    df = pd.json_normalize(data)
    return df


def numpy_use(df: "pd.DataFrame") -> None:
    prices = pd.to_numeric(df['lastPrice'], errors='coerce').to_numpy()

    prices = prices[~np.isnan(prices)]

    if len(prices) > 0:
        avg = np.mean(prices)
        print(f"\nAverage Crypto Price: ${avg:.2f}")


def visualize_data(df: "pd.DataFrame") -> None:
    top_10 = df.head(10).copy()

    top_10['lastPrice'] = pd.to_numeric(top_10['lastPrice'])

    plt.figure(figsize=(10, 6))
    plt.bar(top_10['symbol'], top_10['lastPrice'], color='skyblue')

    plt.xlabel('Crypto Symbol')
    plt.ylabel('Last Price')
    plt.yscale('log')
    plt.title('Top 10 Crypto Prices on Wazirx')

    plt.savefig("matrix_analysis.png")


def main() -> None:
    """ Dependency Check """

    if not is_virtual_env():
        usage_of_venv_instructions()
        sys.exit(1)
    global pd, np, plt, requests
    try:
        import requests
        import pandas as pd
        import numpy as np
        import matplotlib.pyplot as plt
        print("\nLOADING STATUS: Loading programs...\n")

    except (ImportError, ModuleNotFoundError):
        module_checker()

    print("Checking dependencies: ")
    module_checker()
    """ Data Ingestion """
    print("\nAnalyzing Matrix data...")
    url = "https://api.wazirx.com/sapi/v1/tickers/24hr"
    crypto_df = api_request_handler(url)

    """ Numerical Computation and Visulaization"""
    print(f"Processing {len(crypto_df)} data points...")
    print("Generating visualization...")
    visualize_data(crypto_df)
    numpy_use(crypto_df)

    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


if __name__ == "__main__":
    main()
