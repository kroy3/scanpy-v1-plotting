from __future__ import annotations

import scanpy as sc

import scanpy_v1_plotting as pl


def test_scatter_backed(backed_adata):
    sc.pp.pca(backed_adata, chunked=True)
    pl.scatter(backed_adata, color="0", basis="pca", show=False)


def test_dotplot_backed(backed_adata):
    pl.dotplot(backed_adata, ["0", "1", "2", "3"], groupby="cat", show=False)
