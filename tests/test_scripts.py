"""Runs each skill's script on small files with answers worked out by hand:  python -m unittest discover tests"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parent.parent / "skills"


def run(script, files, *args, code=0):
    with tempfile.TemporaryDirectory() as folder:
        for name, text in files.items():
            Path(folder, name).write_text(text, encoding="utf-8")
        r = subprocess.run([sys.executable, str(SKILLS / script), *args], cwd=folder, capture_output=True, text=True, encoding="utf-8", env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
    assert r.returncode == code, r.stderr + r.stdout
    return json.loads(r.stdout) if r.stdout.startswith("{") else r.stdout + r.stderr


class Scripts(unittest.TestCase):
    def test_failed_payments(self):
        sample = (SKILLS / "failed-payment-analysis/assets/sample-invoices.csv").read_text(encoding="utf-8")
        out = run("failed-payment-analysis/scripts/failed_payments.py", {"i.csv": sample}, "i.csv", "--as-of", "2026-12-29")
        usd, eur = out["currencies"]["USD"], out["currencies"]["EUR"]
        self.assertEqual((usd["failed"], usd["mature_invoices"], usd["recovery_rate"]), (6, 5, 0.6))
        self.assertEqual((usd["recovered"], usd["lost"]["invoices"], usd["open"]["amount"]), ({"invoices": 3, "amount": "197.00"}, 1, "539.00"))
        self.assertEqual(usd["median_days_to_recover"], 3)
        self.assertEqual([c["invoice"] for c in usd["contact_first"]], ["SAMPLE-5", "SAMPLE-6"])
        self.assertTrue(usd["contact_first"][0]["past_window"])
        self.assertEqual(eur["recovery_rate"], 1.0)
        self.assertEqual(out["skipped"], {"extra rows for the same invoice": 1, "never failed": 1})

    def test_failed_payments_cents(self):
        out = run("failed-payment-analysis/scripts/failed_payments.py", {"i.csv": "invoice_id,amount,failed_at,paid_at\na,4900,2026-01-01,\n"}, "i.csv", "--as-of", "2026-01-02", "--cents")
        got = out["currencies"]["UNKNOWN"]
        self.assertEqual((got["open"]["amount"], got["recovery_rate"]), ("49", None))

    def test_cohorts(self):
        rows = "customer_id,started_at,cancelled_at\na,2026-01-31,\nb,2026-01-10,2026-02-10\nc,2026-01-10,2026-02-05\nd,2026-02-15,\nd,2026-02-15,\n"
        out = run("cohort-retention-analysis/scripts/cohorts.py", {"c.csv": rows}, "c.csv", "--as-of", "2026-03-30", "--json")
        jan, feb = out["groups"]["all"]
        # Month 1 for the Jan 31 customer is Feb 28. Month 2 is Mar 31, which hasn't happened, so the cell is left out.
        self.assertEqual(jan["months"], [{"month": 1, "kept": 2, "rate": 0.6667}])
        self.assertEqual((feb["customers"], len(feb["months"]), out["skipped"]), (1, 1, {"duplicate ID": 1}))

    def test_mrr(self):
        rows = "customer_id,month,mrr\na,2026-01,100\nb,2026-01,50\nc,2026-01,50\na,2026-02,150\nb,2026-02,20\nd,2026-02,30\na,2026-03,150\nb,2026-03,20\nd,2026-03,30\nc,2026-03,10\n"
        feb, mar = run("mrr-movement/scripts/mrr_movement.py", {"m.csv": rows}, "m.csv")["months"]
        self.assertEqual([feb[k] for k in ("opening", "new", "expansion", "contraction", "churned", "closing")], ["200", "30", "50", "30", "50", "200"])
        self.assertEqual((feb["grr"], feb["nrr"], feb["customers_lost"]), (0.6, 0.85, 1))
        self.assertEqual((mar["new"], mar["returning"]), ("0", "10"))

    def test_mrr_missing_month(self):
        out = run("mrr-movement/scripts/mrr_movement.py", {"m.csv": "customer_id,month,mrr\na,2026-01,1\na,2026-03,1\n"}, "m.csv", code=1)
        self.assertIn("No rows between", out)

    def test_nps(self):
        rows = "score,q\n" + "10,a\n" * 50 + "8,a\n" * 30 + "3,b\n" * 20 + ",b\n12,b\n"
        out = run("nps-survey/scripts/nps.py", {"n.csv": rows}, "n.csv", "--sent", "400", "--by", "q")
        self.assertEqual((out["nps"], out["margin"], out["response_rate"], out["blank"], out["not_a_score"]), (30.0, 15.3, 0.25, 1, 1))
        self.assertTrue(out["largest_two_compared"]["clear_difference"])

    def test_themes(self):
        answers = "id,text\nR1,I couldn’t get it to  sync at all\nR2,n/a\nR3,sync broke twice\n"
        good = {"set_aside": ["R2"], "themes": [{"name": "Sync", "ids": ["R1", "R3"], "quotes": [{"id": "R1", "text": "I couldn't get […] sync"}]}]}
        out = run("cancellation-reason-analysis/scripts/check_themes.py", {"a.csv": answers, "t.json": json.dumps(good)}, "a.csv", "t.json")
        self.assertEqual((out["usable"], out["themes"][0]["customers"], out["problems"]), (2, 2, []))
        bad = {"themes": [{"name": "Sync", "ids": ["R3", "R9"], "quotes": [{"id": "R3", "text": "sync broke three times"}]}]}
        out = run("cancellation-reason-analysis/scripts/check_themes.py", {"a.csv": answers, "t.json": json.dumps(bad)}, "a.csv", "t.json", code=1)
        self.assertEqual(len(out["problems"]), 2)

    def test_signals(self):
        rows = "id,active_days,plan,left\n" + "".join(f"c{i},{i},{'pro' if i % 2 else 'basic'},{1 if i < 10 else 0}\n" for i in range(30))
        out = run("customer-health-score/scripts/signal_check.py", {"s.csv": rows}, "s.csv")
        self.assertEqual((out["signals"][0]["signal"], out["signals"][0]["spread"], out["too_few_lost_to_rely_on"], len(out["signals"])), ("active_days", 1.0, True, 1))


if __name__ == "__main__":
    unittest.main()
