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


if __name__ == "__main__":
    assert balances(2) == [7,3]
    assert balances(99) == [10,0]
    assert sum(balances(2)) == 10
    print("All examples passed")
