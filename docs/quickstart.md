# Quickstart

scanpy depends on this package and uses it as the backend for {mod}`scanpy.pl` unless {attr}`scanpy.settings.preset` selects the v2 preview.
You don’t need to import it yourself:

```python
import scanpy as sc

adata = sc.datasets.pbmc68k_reduced()
sc.pl.umap(adata, color="bulk_labels")
```

See the {doc}`API reference <api>` for where the functions are documented.
