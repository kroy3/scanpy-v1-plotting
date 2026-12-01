# Roadmap

## Remove private scanpy imports

This package started as scanpy’s legacy plotting code
and still imports parts of scanpy’s private API.
Each of these imports ties us to a narrow range of scanpy versions (see `dependencies` in `pyproject.toml`).
The goal is to import only public scanpy API.

For each import, either copy it here, use a public scanpy equivalent, or make it public in scanpy
(or in [scverse-misc] when other packages need it too).

Already done:

- compatibility types and helpers (`CSBase`, `DaskArray`, `SeedLike`, `RNGLike`, `Default`, `set_module`, `warn`,
  `doc_params`, `check_use_raw`, `get_basis_key`, `get_literal_vals`, `own_deprecations`) live in `_compat.py`
  (`own_deprecations` matches scanpy’s deprecation message text, so update it if scanpy rewords them)
- the doctest markers in `_doctests.py`, the `doc_rng` and `doc_neighbors_key` fragments in `_docs.py`
- paga’s graph, ForceAtlas2 and group-association helpers are copied into `_tools/paga.py`
- `sanitize_anndata` became the public `AnnData.strings_to_categoricals()`,
  and `with_cat_dtype`, `_anndata_to_wishbone` and `_LegacyRng.wrap_global(1)` are inlined

[scverse-misc]: https://github.com/scverse/scverse-misc

The `scanpy>=1.13,<1.15` pin can only be relaxed once the last item in [Make public in scanpy](#make-public-in-scanpy-or-remove-reason-to-use-them) is done.

### Use public scanpy API

- [ ] `scanpy.get._aggregated._aggregate`, `AggType`: `_baseplot_class.py`
  (wrap the array in an `AnnData` and use `scanpy.get.aggregate(…).layers[func]`; check dask arrays and `keep_sparse=False`; `AggType` is a `Literal`, so copy it)
- [ ] `scanpy.plotting._common.highest_expr_genes`: `_qc.py` (shared with scanpy’s v2 plotting)

### Make public in scanpy (or remove reason to use them)

These encode scanpy’s own storage layout or its old random behaviour, so a copy would drift from scanpy.
Keep importing them until scanpy makes them public:

- [ ] `scanpy._utils.NeighborsView`: `_utils.py` (where scanpy stores its neighbors graphs, with fallback to `.uns`)
- [ ] `scanpy._keys._existing_preset_keys`: `_tools/scatterplots.py` (where each preset stores its embeddings)
- [ ] `scanpy.get._use._check_mask`: `_tools/scatterplots.py` (depends on `AdRef` resolution)
- [ ] `scanpy._utils.random._LegacyRng`, `_accepts_legacy_random_state`: `_tools/paga.py` (reproduces old `RandomState` results exactly)
- [ ] `scanpy._utils.random._set_igraph_rng`: `_tools/paga.py` (or move it to [scverse-misc], since any package running igraph with a numpy `Generator` needs it)

### Move to scverse-misc

Other packages import these from us (see `3rd party imports.md`).
They are undocumented and therefore private, but the usage shows demand for a shared public API:

- [ ] `set_colors_for_categorical_obs`, `set_default_colors_for_categorical_obs`, `validate_palette`, and `palettes.default_20/28/102`
  (squidpy, scirpy, spatialdata-plot, napari-spatialdata, liana).
  They don’t depend on matplotlib: they read and write the `.uns[f"{key}_colors"]` convention.
- [ ] Maybe in a `[plot]` extra: `_add_categorical_legend`, `_panel_grid` (squidpy, spatialdata-plot).
- Not `savefig_or_show`: it reads scanpy’s settings (`figdir`, `autosave`), so if it becomes public, that should be here.

### Tests

The tests use scanpy’s private test helpers, which ship in scanpy’s wheel as `testing.scanpy`:

- [ ] pytest plugin (`-p testing.scanpy._pytest` in `pyproject.toml`) and its fixtures: `tests/conftest.py`.
  It also handles the doctest markers from `_doctests.py`.
- [ ] `testing.scanpy._pytest.marks.needs` / `testing.scanpy._pytest.needs`: `tests/test_paga.py`, `tests/test_pbmc3k.py`, `tests/test_plotting.py`
- [ ] `testing.scanpy._pytest.context`, `params.ARRAY_TYPES`, `params.param_with`: `tests/test_plotting.py`
- [ ] `testing.scanpy._helpers.data` (`krumsiek11`, `pbmc3k`, `pbmc3k_processed`, `pbmc68k_reduced`):
  `tests/test_plotting.py`, `tests/test_paga.py`, `tests/embedded/test_embeddings.py`
