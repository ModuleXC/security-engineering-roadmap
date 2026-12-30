"""Compare a lesson's CloudFormation fragment with saved S3 responses. No AWS calls."""
import argparse
import json
from pathlib import Path

CASES = Path(__file__).with_name("s3_cases.json")
FIELDS = ("BlockPublicAcls", "IgnorePublicAcls", "BlockPublicPolicy", "RestrictPublicBuckets")
EXIT = {"PASS": 0, "FAIL": 1, "UNKNOWN": 2}


def field(obj, *path):
    """Treat unavailable fields or unexpected shapes as missing evidence."""
    for key in path:
        if not isinstance(obj, dict):
            return None
        obj = obj.get(key)
    return obj


def review(template, snapshot):
    """Check only the ModelStore bucket's four flags and the policy status."""
    resource = field(template, "Resources", "ModelStore")
    if field(resource, "Type") != "AWS::S3::Bucket":
        return "UNKNOWN", ["expected ModelStore of type AWS::S3::Bucket"]
    if field(snapshot, "logicalId") != "ModelStore":
        return "UNKNOWN", ["cannot match snapshot to ModelStore"]

    failures, gaps = [], []
    for name in FIELDS:
        declared = field(resource, "Properties", "PublicAccessBlockConfiguration", name)
        observed = field(snapshot, "blockResponse", "PublicAccessBlockConfiguration", name)
        # A weakened template must not silently become the new security baseline.
        for source, value in (("template", declared), ("observed", observed)):
            if type(value) is not bool:
                gaps.append(f"{source}.{name}: need boolean")
            elif value is False:
                failures.append(f"{source}.{name}: expected true")
        if type(declared) is bool and type(observed) is bool and declared != observed:
            failures.append(f"drift: {name}")

    public = field(snapshot, "policyResponse", "PolicyStatus", "IsPublic")
    if type(public) is not bool:
        gaps.append("PolicyStatus.IsPublic: need boolean")
    elif public:
        failures.append("PolicyStatus.IsPublic: expected false")

    # Preserve gaps even when another check already rules out approval.
    status = "FAIL" if failures else "UNKNOWN" if gaps else "PASS"
    return status, failures + gaps


def unique_keys(items):
    result = {}
    for name, value in items:
        if name in result:
            raise ValueError(f"duplicate key: {name}")
        result[name] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", help="snapshot name, e.g. before, partial, after")
    parser.add_argument("--file", type=Path, default=CASES, help="local exercise JSON")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    case = field(data, "snapshots", args.case)
    if case is None:
        parser.error("snapshot not found")
    status, reasons = review(field(data, "template"), case)
    print(f"{args.case}: {status}")
    for reason in reasons:
        print(f"  {reason}")
    return EXIT[status]


if __name__ == "__main__":
    raise SystemExit(main())
