# openbark-dataset

Schema, data card, and validation tools for the OpenBark dog vocalization dataset.

- Data license: CC-BY-4.0 (`LICENSE-DATA`). Tool code: Apache-2.0 (`LICENSE`).
- Releases are versioned (v0.1, v0.2, ...) and published to Hugging Face Datasets with a Zenodo DOI.
- `schema/clip.schema.json` defines one clip's metadata record.
- `tools/validate.py <dir>` checks every sidecar JSON against the schema.
- `DATACARD.md` covers collection method, labels, known biases, privacy.
