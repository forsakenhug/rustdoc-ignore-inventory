# Rustdoc Ignore Inventory

List source lines where Rust examples opt out of doctest execution or compilation using `ignore` or a target-specific `ignore-*` flag. Unlike a doctest pass count, the report points to the text to review, and a source-only check needs no Cargo dependencies.

```sh
python rustdoc_ignore_inventory.py src/lib.rs docs/example.md
python rustdoc_ignore_inventory.py --deny src/lib.rs
python -m unittest -v
```

Checks ordinary top-level fenced blocks in Rust line doc comments (`///`, `//!`) and standalone Markdown files. It is not a Rust parser or a full CommonMark implementation; it does not cover block or attributed docs, included/generated docs, or arbitrary fence nesting inside lists. It lists annotations regardless of whether they are justified; it does not compile code, run the examples, or replace `cargo test --doc`. A `no_run` example is not flagged: Rustdoc still compile-checks it when selected.
