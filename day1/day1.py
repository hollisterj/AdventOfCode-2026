import pandas as pd
from pathlib import Path

def main():
    ids = pd.Series([int(x) for x in Path('day1.input').read_text().splitlines()])
    print(ids.value_counts().keys()[:3].to_series().product())
    print(ids.value_counts().keys()[-3:].to_series().product())
    
if __name__ == '__main__':
    main()