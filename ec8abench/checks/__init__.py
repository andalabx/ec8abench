"""The ``make test`` evidence checks, shipped in the wheel (T912).

Each module is reachable as ``python3 -m ec8abench.checks.<module>``:

    check_c3        make check-c3 and check-c3-full (pass the tree)
    check_c4        make check-c4
    check_trees     make check-trees
    check_labels    make check-labelkeys
    check_sync      make check-sync (needs --manifest and the trees)
    gen_scores      make check-scores (needs template, table, gold)

In a source checkout the defaults point at the committed evidence
trees. In an installed wheel there are no committed trees, so pass
--records-dir (or the module equivalent) explicitly. check-scores
also needs --template, --target and --sentinel-gold from a checkout;
its aggregate-hash gate runs on the bundled fixtures alone.
"""
