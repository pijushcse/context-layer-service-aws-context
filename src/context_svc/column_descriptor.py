import csv, sys, boto3

DB = "northpeak"
DRY_RUN = "--dry-run" in sys.argv
glue = boto3.client("glue")   # set AWS_REGION / AWS_PROFILE first

by_table = {}
with open("context/column_descriptions.csv") as f:
    for r in csv.DictReader(f):
        by_table.setdefault(r["table"], {})[r["column"]] = r["description"]

KEEP = ("Name", "Description", "Owner", "Retention", "StorageDescriptor",
        "PartitionKeys", "TableType", "Parameters")

for table, cols in by_table.items():
    try:
        t = glue.get_table(DatabaseName=DB, Name=table)["Table"]
    except glue.exceptions.EntityNotFoundException:
        print(f"SKIP {table}: table not found (did the crawler finish?)")
        continue

    found = set()
    for c in t["StorageDescriptor"]["Columns"]:
        if c["Name"] in cols:
            c["Comment"] = cols[c["Name"]]
            found.add(c["Name"])
    missing = set(cols) - found
    if missing:
        print(f"WARN {table}: columns not found {sorted(missing)}")

    if DRY_RUN:
        print(f"DRY-RUN {table}: would update {sorted(found)}")
        continue

    table_input = {k: v for k, v in t.items() if k in KEEP}
    glue.update_table(DatabaseName=DB, TableInput=table_input)
    print(f"UPDATED {table}: {sorted(found)}")