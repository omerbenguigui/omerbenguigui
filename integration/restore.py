"""Two local processes use different Studio checkouts. Only transport is simulated."""
import json
import os
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch


def run_device(stage, root):
    import cloud
    from service import connect, execute

    exchange = root / "slot.json"
    database = connect(root / (stage + ".sqlite"))
    session = {}
    view = {}

    def action(op, **fields):
        nonlocal view
        payload = dict(op=op, firm=view.get("firm"), version=view.get("version"), **fields)
        with database:
            view = execute(database, session, payload, "2026-04-02")
        return view.get("data", {})

    def transport(path, method, body=None, token=None):
        if method == "POST":
            exchange.write_text(json.dumps([dict(**body, version=1)]))
        elif method != "GET":
            raise ValueError(method)
        return json.loads(exchange.read_text())

    try:
        with patch.object(cloud, "request", transport):
            action("register", user=stage, password="local example only")
            session["cloud"] = ("simulated-session", "same-owner")
            args = dict(slot=1, secret="temporary demo secret")
            if stage == "Source":
                action("create", name="Sample bakery")
                action("item", code="003", name="Loaf", icon="Bread", qty=10, cost="2", price="5.55")
                action("checkout", cart={"003": 2}, paid="20")
                action("return", id=1, code="003", qty=1)
                action("sync", **args)
                assert "Loaf" not in exchange.read_text()
                print("MiniMarket | sold two, returned one, saved encrypted slot 1")
            else:
                try:
                    action("restore", slot=1, secret="incorrect passphrase")
                except ValueError as err:
                    assert "passphrase" in str(err)
                else:
                    raise AssertionError("Incorrect passphrase accepted")
                data = action("restore", **args)
                assert data["items"]["003"]["name"] == "Loaf"
                assert sum(r["cash"] for r in data["ledger"]) == 555
                assert sum(r["net"] for r in data["ledger"]) == 355
                assert sum(lot["qty"] for lot in data["lots"]) == 9
                print("Budget Manager | rejected wrong passphrase, restored cash 5.55, profit 3.55, stock 9")
    finally:
        database.close()


if __name__ == "__main__":
    if len(sys.argv) == 3:
        run_device(sys.argv[1], Path(sys.argv[2]))
    else:
        workspace = Path(__file__).resolve().parents[2]
        with TemporaryDirectory() as folder:
            for stage, repo in [("Source", "MiniMarket-C-Project"), ("Target", "Budget-System")]:
                env = dict(os.environ, PYTHONPATH=str(workspace / repo / "studio"))
                subprocess.run([sys.executable, __file__, stage, folder], env=env, check=True)
