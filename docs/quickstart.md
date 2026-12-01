# Quickstart

scanpy-v1-plotting works on {class}`~anndata.AnnData` objects: {mod}`scanpy_v1_plotting.pp` preprocesses them, {mod}`scanpy_v1_plotting.tl` computes on them and {mod}`scanpy_v1_plotting.pl` plots them.

```python
import numpy as np
from anndata import AnnData

import scanpy_v1_plotting

adata = AnnData(np.random.normal(size=(20, 10)))

scanpy_v1_plotting.pp.basic_preproc(adata)
scanpy_v1_plotting.tl.basic_tool(adata)
scanpy_v1_plotting.pl.basic_plot(adata)
```

The {doc}`tutorials <notebooks/example>` go into more detail and the {doc}`API reference <api>` lists every function.
