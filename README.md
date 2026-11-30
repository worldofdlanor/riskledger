# RiskLedger

A local risk register for assigning ownership, scoring likelihood and impact, mapping risks to example NIST CSF 2.0 categories, and recording remediation evidence. Open risks are ranked by score.

```sh
python risk.py
python -m unittest -v
```

The scoring scale is intentionally simple: likelihood and impact each range from 1 to 5; their product sets the priority. Closing a risk requires a nonempty evidence reference. The example risks and evidence are fictional.

This is a workflow prototype rather than a compliance assessment or certification. Category mappings are illustrative and should be reviewed against the official framework.

Development note: AI-assisted implementation; reproducible examples and tests are included.
