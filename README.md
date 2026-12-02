# CloudGuard Checklist

Offline cloud-security control evaluator for small teams. Feed it a JSON checklist exported from a review and get weighted coverage, open gaps, and a remediation priority.

## Run

~~~powershell
python -m unittest discover -s .
python cloudguard_checklist.py checklist.json
~~~

The project does not connect to AWS, Azure, GCP, or any account. It evaluates only the evidence statuses supplied by the operator.

## Status values

Use pass, fail, or unknown. Each control can include owner, evidence, weight, and recommendation.

## License

MIT
