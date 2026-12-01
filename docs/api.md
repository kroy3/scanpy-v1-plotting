# API

```{eval-rst}
.. module:: scanpy_v1_plotting
.. currentmodule:: scanpy_v1_plotting
```

This package provides scanpy’s legacy matplotlib plotting functions.
In scanpy < 2 you can also use them via {mod}`scanpy.pl` (the default backend for {attr}`scanpy.settings.preset`)
and {mod}`scanpy.external.pl`.

```python
import scanpy_v1_plotting as pl
```

## Generic

```{eval-rst}
.. autosummary::
   :nosignatures:
   :toctree: generated/

   scatter
   heatmap
   dotplot
   tracksplot
   violin
   stacked_violin
   matrixplot
   clustermap
   ranking
   dendrogram
```

## Classes

These classes allow fine tuning of visual parameters.

```{eval-rst}
.. autosummary::
   :nosignatures:
   :toctree: generated/classes

   DotPlot
   MatrixPlot
   StackedViolin
```

## Preprocessing

Methods for visualizing quality control and results of preprocessing functions.

```{eval-rst}
.. autosummary::
   :nosignatures:
   :toctree: generated/

   highest_expr_genes
   highly_variable_genes
   scrublet_score_distribution
```

## Tools

Methods that extract and visualize tool-specific annotation in an {class}`~anndata.AnnData` object.
For most functions in {mod}`scanpy.tl`, there is a function with the same name here.

### PCA

```{eval-rst}
.. autosummary::
   :nosignatures:
   :toctree: generated/

   pca
   pca_loadings
   pca_variance_ratio
   pca_overview
```

### Embeddings

```{eval-rst}
.. autosummary::
   :nosignatures:
   :toctree: generated/

   umap
   tsne
   diffmap
   draw_graph
   spatial
   embedding
   embedding_density
```

### Branching trajectories and pseudotime, clustering

Visualize clusters using one of the embedding methods passing e.g. `color='leiden'`.

```{eval-rst}
.. autosummary::
   :nosignatures:
   :toctree: generated/

   dpt_groups_pseudotime
   dpt_timeseries
   paga
   paga_path
   paga_compare
   correlation_matrix
```

### Marker genes

```{eval-rst}
.. autosummary::
   :nosignatures:
   :toctree: generated/

   rank_genes_groups
   rank_genes_groups_violin
   rank_genes_groups_stacked_violin
   rank_genes_groups_heatmap
   rank_genes_groups_dotplot
   rank_genes_groups_matrixplot
   rank_genes_groups_tracksplot
```

### Simulations

```{eval-rst}
.. autosummary::
   :nosignatures:
   :toctree: generated/

   sim
```

## Settings

```{eval-rst}
.. autosummary::
   :nosignatures:
   :toctree: generated/

   set_rcParams_scanpy
   set_rcParams_defaults
   palettes
```

## External

Plotting functions for {mod}`scanpy.external` tools.

```{eval-rst}
.. module:: scanpy_v1_plotting.external
.. currentmodule:: scanpy_v1_plotting

.. autosummary::
   :nosignatures:
   :toctree: generated/

   external.phate
   external.trimap
   external.harmony_timeseries
   external.sam
   external.wishbone_marker_trajectory
```
