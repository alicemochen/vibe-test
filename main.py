import pandas as pd
import numpy as np

df = pd.DataFrame({
    "x": np.arange(5),
    "y": np.arange(5) ** 2,
})

print(df)