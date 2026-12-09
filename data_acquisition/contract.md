# Data Acquisition, Versioning and Automation

Responsibility: Shared, explicitly invoked file acquisition and immutable snapshot integrity for Portfolio project pipelines.

Boundaries: This foundation does not select scientific data, authorize rights, extract archives, transform observations, schedule jobs, manage Registry entries, invoke the Builder, or publish files.

## Minimal interface

`Resource` describes one artifact: source ID, release ID, resource ID, official HTTPS URL, original filename, source terms URL, attribution, maximum download size, and optional expected SHA-256. IDs are lowercase snake_case or kebab-case; releases use stable tokens. The caller establishes rights and allowed hosts before constructing a resource. Never put credentials, personal identifiers or signed access tokens in URLs or receipts.

`acquire(resource, root)` is an explicit network operation unless a pinned local snapshot exists and passes verification. It streams bounded bytes into a temporary sibling directory, checks status, length and SHA-256, records provenance, and publishes the snapshot by directory rename under an exclusive writer lock. The timeout is per blocking socket operation, not a total deadline. Retries are limited to selected transport/HTTP errors; integrity, contract and permission failures are not retried. It does not automatically accept a changed dataset for analysis: the caller must explicitly pin the reviewed digest. A first unpinned download establishes observed integrity, not source authenticity beyond HTTPS or scientific correctness.

`verify_snapshot(path, resource)` checks receipt format, resource identity, content length and SHA-256 against actual bytes and the directory name. It does not contact the origin or certify rights, schema or study design.

## Storage and recovery

The operator supplies a trusted private persistent directory outside all repository worktrees and public build trees. Layout: `root/source_id/release/resource_id/sha256/` containing the original file and `receipt.json`. The receipt is local acquisition evidence, not an additional Registry. Never manually overwrite a snapshot; changed bytes create a distinct digest directory. No garbage collection. If interrupted, inspect an incomplete staging directory or stale lock before any authorized cleanup; never remove locks blindly. Storage must support atomic same-filesystem rename. Local integrity assumes a trusted storage owner; hashes and receipts are not signatures. Retain exact bytes for reproducibility where terms permit.

Project-specific versioned provenance references will use the approved digest and release, selected fields and schema, attribution and terms, transformation-code revision, and linkage to analytical outputs; reuse existing project documentation/metadata where possible. Small authorized UCI datasets may be versioned after G03/G04. PNAD and NHANES raw microdata stay outside Git and the Builder. No downloads occur during imports or site builds.

## Source-specific contracts (pending acquisition and inspection)

| Project | Source/release | Required source-level controls |
|---|---|---|
| Breast Cancer Classification | UCI Wisconsin Diagnostic | Official archive and metadata; check member names, file format, target encoding, ID uniqueness, 30 predictors and expected rows; exclude ID from features. |
| Cardiovascular Patient Segmentation | UCI Heart Disease | Four center files, original variable descriptions, missing-value tokens, center provenance and harmonization; keep clinical outcome outside clustering; no assumed pooled row count. |
| Diabetes Screening and Risk Factor Analysis | NHANES 2021–2023 | Pin each selected XPT and corresponding documentation; validate SEQN keys, merge cardinalities, eligibility, lab/subsample weights, strata and PSU; no identifiable linkage or clinical tool. |
| Labor Market and Wage Modeling | PNAD Contínua 2026T3 | Pin quarterly microdata and matching layout/dictionary/deflators; selective reading, weight and design validation, harmonize any independently approved comparison. |
| E-commerce Customer Experience and Sentiment Analysis | Olist | Blocked pending rights decision; no adapter or acquisition in this release. |

Archives remain unopened by the shared core. Any later adapter must check allowed member names, paths, uncompressed size and file types before extraction, reject traversal and symlinks, and validate source-specific schemas. Analysis must use accepted pinned snapshots only. Periodic checks, automatic version detection, retroactive integration, scheduler, DVC/LFS and new infrastructure are deferred.

## Synthetic tests

From the Portfolio root, run `python -B -m unittest discover -s data_acquisition/tests -v`. No third-party dependency or external request is required. These tests do not demonstrate real acquisition, server compatibility, security certification or scientific validity.
