# Publish evidence, 2026-12-09

Ticket T531. Everything below is copied from commands run on this host. Paths
under `/home/pierce/.hermes/cache/scratch/` are throwaway virtualenvs.

## 1. The repository exists and is public

    $ gh api /repos/andalabx/ec8abench --jq '.full_name, .visibility, .default_branch'
    andalabx/ec8abench
    public
    main

Anonymous read, no credential helper, no token:

    $ GIT_TERMINAL_PROMPT=0 git -c credential.helper= ls-remote https://github.com/andalabx/ec8abench
    5ca552e1d6d92541fb8081424634e3dcb5d706b2   HEAD
    5ca552e1d6d92541fb8081424634e3dcb5d706b2   refs/heads/main

    $ curl -sL -o /dev/null -w '%{http_code} %{size_download}\n' \
        https://codeload.github.com/andalabx/ec8abench/tar.gz/refs/heads/main
    200 53854

## 2. Install on a clean interpreter, Python 3.14.9

    $ python3 -m venv clean1
    $ ./clean1/bin/pip install --no-cache-dir "git+https://github.com/andalabx/ec8abench"
    Successfully installed ec8abench-1.0.0

Resolved commit, from the installed metadata:

    $ cat clean1/lib/python3.14/site-packages/ec8abench-1.0.0.dist-info/direct_url.json
    {"url": "https://github.com/andalabx/ec8abench",
     "vcs_info": {"commit_id": "5ca552e1d6d92541fb8081424634e3dcb5d706b2", "vcs": "git"}}

Nothing else was installed: the runtime has no dependencies.

## 3. One command, run outside the repository

    $ mkdir elsewhere && cd elsewhere
    $ /home/pierce/.hermes/cache/scratch/clean1/bin/ec8abench score
    EC8ABench synthetic-20, 20 sheets (bundled fixture set v1.0.0)

      sheets scored              20
      field exact match (micro)  61/77 = 0.792208
      row F1                     0.915789  (TP 87, FP 6, FN 10)
      row precision / recall     0.935484 / 0.896907
      status accuracy            0.850000
      arithmetic F1              0.800000
      ECE (10 bins, n=165)       0.039879
      report sha256              f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6

      per-party F1  ADC 0.941  APC 0.923  NNPP 0.923  PDP 0.923  LP 0.872

Exit code 0. `ec8abench verify` on the same install ends
`ACCEPTANCE PASS: 20 fixtures, row F1 0.915789, field micro 61/77, ECE 0.039879`.

## 4. Same numbers on a second interpreter

Python 3.12.3, separate venv, same git URL:

    $ diff elsewhere/score.txt elsewhere312/s312.txt
    (no output)
    $ sha256sum elsewhere312/s312.txt
    8e32c9e71174d5640507a52bedc3e2e3b52d68771806bad22b51eacd258ab3a4  s312.txt

The table bytes are identical, so the report hash is identical across
interpreters. The scoring code imports no network module
(`grep -rn "import socket\|import urllib\|import http\|import requests\|urlopen"`
over `ec8abench/` returns nothing), so a run needs no network after install.

## 5. The report is the published report

    $ ec8abench score --out r1.json -q > /dev/null
    $ sha256sum r1.json
    f5e8f22001e956d93fa55064b83119c25e7933d236b49d103ca84fa63ae1d2b6  r1.json

That is the hash recorded with the fixture set in
`ec8abench/data/manifest.json` and the hash printed by the table.

## 6. Tests

    $ python -m unittest discover -s tests
    Ran 45 tests
    OK (skipped=10)

The ten skips are image-byte checks that need the optional Pillow extra:

    $ pip install "ec8abench[test] @ git+https://github.com/andalabx/ec8abench"
    $ python -c "import PIL, jsonschema, ec8abench"
    extras ok 13.0.0 4.26.0 1.0.0

## Limits

One host was used, with two interpreters in isolated virtualenvs and no
access to the repository checkout. That is cold-install and cross-interpreter
evidence, not evidence from a physically separate machine. The synthetic
fixtures measure the scorer, not an OCR model; no real INEC sheet is in the
package.
