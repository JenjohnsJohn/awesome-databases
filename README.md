# Awesome Databases

Roll back both sides of a transfer when the destination is missing.

## Decision

Compare two independent updates with a single transaction. Make the second update affect zero rows. Raise an error before leaving the transaction and inspect the first account again. Test concurrent writers separately under the isolation level your application uses.

## Reading path

1. [Choose a transaction boundary](https://www.sqlite.org/lang_transaction.html)
2. [Check SQLite isolation](https://www.sqlite.org/isolation.html)
3. [Compare PostgreSQL isolation levels](https://www.postgresql.org/docs/current/transaction-iso.html)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
import sqlite3


def balances(destination):
    db = sqlite3.connect(":memory:")
    try:
        db.execute("CREATE TABLE a(id INTEGER PRIMARY KEY, units INTEGER)")
        db.execute("INSERT INTO a VALUES (1,10),(2,0)")
        db.commit()
        try:
            with db:
                db.execute("UPDATE a SET units=units-3 WHERE id=1")
                if not db.execute("UPDATE a SET units=units+3 WHERE id=?", (destination,)).rowcount:
                    raise LookupError
        except LookupError:
            pass
        return [r[0] for r in db.execute("SELECT units FROM a ORDER BY id")]
    finally:
        db.close()

assert balances(2) == [7,3]
assert balances(99) == [10,0]
assert sum(balances(2)) == 10
```

## Limitations

SQLite in memory with integer units and one connection. Concurrent schedules and database-specific lock retries require separate tests. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
