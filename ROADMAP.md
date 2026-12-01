# Roadmap

## Remove private scanpy imports

This package started as scanpy’s legacy plotting code
and still imports parts of scanpy’s private API.
Each of these imports ties us to a narrow range of scanpy versions (see `dependencies` in `pyproject.toml`).
The goal is to import only public scanpy API.

For each import, either copy it here, use a public scanpy equivalent, or make it public in scanpy
(or in [scverse-misc] when other packages need it too).

Already done: compatibility types and helpers (`CSBase`, `DaskArray`, `SeedLike`, `RNGLike`, `Default`, `set_module`, `warn`) live in `_compat.py`,
and the doctest markers in `_doctests.py`.

[scverse-misc]: https://github.com/scverse/scverse-misc

### Docstrings

- [ ] `scanpy._utils._doc_params`: `_anndata.py`, `_dotplot.py`, `_matrixplot.py`, `_qc.py`, `_stacked_violin.py`, `_tools/__init__.py`, `_tools/paga.py`, `_tools/scatterplots.py`, `external.py`
- [ ] `scanpy._docs.doc_rng`: `_tools/paga.py`
- [ ] `scanpy.neighbors._doc.doc_neighbors_key`: `_docs.py`

### AnnData handling

- [ ] `scanpy._utils.sanitize_anndata`: `_anndata.py`, `_baseplot_class.py`, `_tools/__init__.py`, `_tools/scatterplots.py`
- [ ] `scanpy._utils.check_use_raw`: `_anndata.py`, `_baseplot_class.py`
- [ ] `scanpy._utils.own_deprecations`: `_anndata.py`, `_tools/__init__.py`
- [ ] `scanpy._utils.get_literal_vals`: `_anndata.py`
- [ ] `scanpy._utils.with_cat_dtype`: `_tools/__init__.py`
- [ ] `scanpy._utils.NeighborsView`: `_utils.py`
- [ ] `scanpy._utils._get_basis_key`: `_tools/__init__.py`, `_tools/scatterplots.py`, `_utils.py`
- [ ] `scanpy.get._use._check_mask`: `_tools/scatterplots.py`
- [ ] `scanpy._keys._existing_preset_keys`: `_tools/scatterplots.py`

### Computations shared with scanpy

- [ ] `scanpy.get._aggregated._aggregate`, `AggType`: `_baseplot_class.py` (public alternative to check: `scanpy.get.aggregate`)
- [ ] `scanpy.tools._draw_graph.fa2_positions`, `coerce_fa2_layout`, `_Layout`: `_tools/paga.py`, `_tools/scatterplots.py`
- [ ] `scanpy._utils` (imported as a module) in `_tools/paga.py`:
  `compute_association_matrix_of_groups`, `get_associated_colors_of_groups`, `get_igraph_from_adjacency`, `moving_average`
- [ ] `scanpy.plotting._common.highest_expr_genes`: `_qc.py` (shared with scanpy’s v2 plotting)
- [ ] `scanpy.external.tl._wishbone._anndata_to_wishbone`: `external.py`

### Random number generation

- [ ] `scanpy._utils.random._LegacyRng`: `_tools/__init__.py`, `_tools/paga.py`
- [ ] `scanpy._utils.random._accepts_legacy_random_state`, `_set_igraph_rng`: `_tools/paga.py`

### Tests

The tests use scanpy’s private test helpers, which ship in scanpy’s wheel as `testing.scanpy`:

- [ ] pytest plugin (`-p testing.scanpy._pytest` in `pyproject.toml`) and its fixtures: `tests/conftest.py`.
  It also handles the doctest markers from `_doctests.py`.
- [ ] `testing.scanpy._pytest.marks.needs` / `testing.scanpy._pytest.needs`: `tests/test_paga.py`, `tests/test_pbmc3k.py`, `tests/test_plotting.py`
- [ ] `testing.scanpy._pytest.context`, `params.ARRAY_TYPES`, `params.param_with`: `tests/test_plotting.py`
- [ ] `testing.scanpy._helpers.data` (`krumsiek11`, `pbmc3k`, `pbmc3k_processed`, `pbmc68k_reduced`):
  `tests/test_plotting.py`, `tests/test_paga.py`, `tests/embedded/test_embeddings.py`
