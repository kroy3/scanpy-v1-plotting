# Quickstart

scanpy depends on this package and uses it as the backend for {mod}`scanpy.pl` unless {attr}`scanpy.settings.preset` selects the v2 preview.
You can also use it directly:

```python
import scanpy as sc
import scanpy_v1_plotting as pl

adata = sc.datasets.pbmc68k_reduced()
pl.umap(adata, color="bulk_labels")
```

See the {doc}`API reference <api>` for where the functions are documented.
