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

    def test_stress_runs(self):
        ok = {"profile": "price", "result": "done", "screens": [{"name": "reason", "can_continue": True, "screenshot": "a"}, {"name": "offer", "offer": "Pause", "accepted": False, "can_continue": True, "screenshot": "b"}], "billing": {"expected": "ends", "found": "ends"}}
        bad = {"profile": "annual", "round": 2, "result": "blocked", "screens": [{"name": "offer", "offer": "pause", "can_continue": True}, {"name": "offer 2", "offer": "50% off", "can_continue": False}]}
        out = run("cancel-flow-stress-test/scripts/score_runs.py", {"a.json": json.dumps(ok), "b.json": json.dumps(bad)}, ".", "--approved", "pause")
        self.assertEqual((out["runs"], out["passed_everything"], out["finished"], out["billing_not_checked"]), (2, 1, 1, 1))
        self.assertEqual([p["level"] for p in out["problems"]], ["critical", "high", "high", "high"])
        self.assertEqual(out["table"][1]["checks"]["evidence"], "missing")
        # Giving up isn't a billing bug when nothing changed, and a wrong yearly renewal is one.
        quit_early = {**ok, "result": "gave_up", "path": ["Home"], "billing": {"expected": "unchanged", "found": "active, renews", "matches": True}}
        yearly = {**ok, "profile": "yearly", "round": "finish", "billing": {"expected": "ends", "found": "renews", "matches": False}}
        out = run("cancel-flow-stress-test/scripts/score_runs.py", {"a.json": json.dumps(quit_early), "b.json": json.dumps(yearly)}, ".")
        self.assertEqual([r["checks"]["billing"] for r in out["table"]], ["pass", "fail"])
        self.assertEqual((out["table"][0]["pages_to_find_it"], out["reached_the_end"]), (1, 1))

    def test_panel(self):
        rows = "email,plan,months\n" + "".join(f"x{i}@example.com,{'pro' if i < 6 else 'basic' if i < 9 else 'team'},{i}\n" for i in range(10))
        out = run("customer-panel/scripts/panel.py", {"c.csv": rows}, "build", "c.csv", "--by", "plan", "--size", "5", "--band", "months=3,6")
        self.assertEqual([(g["group"], g["seats"]) for g in out["groups"]], [("pro", 3), ("basic", 2), ("team", 0)])
        self.assertEqual((out["not_represented"], out["columns_removed"]), (["team"], ["email"]))
        self.assertNotIn("@", json.dumps(out["panel"]))
        self.assertIn(out["panel"][0]["facts"]["months"], ("under 3", "3 to under 6"))
        said = [{"seat": s, "group": "pro", "version": v, "choice": c} for s, v, c in [(1, "a", "stay"), (2, "a", "stay"), (1, "b", "leave"), (2, "b", "stay"), (1, "past", "stay"), (2, "past", "leave"), (2, "past", "stay")]]
        out = run("customer-panel/scripts/panel.py", {"a.json": json.dumps(said)}, "tally", "a.json", "--actual", "stay=0.9,leave=0.1")
        self.assertEqual((out["compare"]["changed_their_answer"], out["repeated_answers_ignored"], out["reality_check"]["largest_gap_points"]), (1, 1, 40.0))
        self.assertTrue(out["reality_check"]["use_the_panel_for"].startswith("objections only"))

    def test_claims(self):
        c = {"competitor": "Acme", "topic": "pricing", "field": "Pro price", "value": "$49", "quote": "$49 a month", "url": "https://example.com", "seen_on": "2026-12-01"}
        out = run("competitor-war-room/scripts/claims.py", {"c.json": json.dumps([c, {**c, "url": ""}, {**c, "seen_on": "2026-01-01"}, {**c, "value": "$59", "checker": "confirmed"}, {**c, "checker": "rejected"}])}, "check", "c.json", "--today", "2026-12-30")
        self.assertEqual((out["accepted_count"], out["rejected_count"], out["not_double_checked"], len(out["conflicts"])), (2, 3, 1, 1))
        out = run("competitor-war-room/scripts/claims.py", {"o.json": json.dumps([c, {**c, "field": "Seats"}]), "n.json": json.dumps([{**c, "field": "pro  price", "value": "$59"}, {**c, "field": "Trial"}])}, "diff", "o.json", "n.json")
        self.assertEqual((out["changed"][0]["before"], len(out["new"]), len(out["not_found_this_time"])), ("$49", 1, 1))

    def test_leads(self):
        rows = "person,url,channel,need,timing,fit,evidence,posted_on\na,https://x.co/1,forum,3,3,3,words,2026-12-28\nb,https://x.co/2,forum,3,3,3,words,2026-10-01\nA,https://x.co/3,forum,3,3,3,words,2026-12-28\nc,,forum,3,3,3,words,2026-12-28\nd,https://x.co/4,forum,3,3,0,words,2026-12-28\ne,https://x.co/5,forum,9,3,1,words,2026-12-28\n"
        out = run("first-100-customers/scripts/leads.py", {"l.csv": rows}, "rank", "l.csv", "--today", "2026-12-30")
        self.assertEqual([(x["person"], x["score"]) for x in out["contact_first"]], [("a", 12), ("b", 10)])
        self.assertEqual(len(out["left_out"]), 4)
        log = "person,channel,stage\n" + "".join(f"p{i},email,sent\n" for i in range(20)) + "q,forum,sent\nq,forum,customer\nr,forum,customer\ns,forum,replied\n"
        out = run("first-100-customers/scripts/leads.py", {"l.csv": log}, "channels", "l.csv")
        self.assertEqual([(c["channel"], c["sent"], c["customer"], c["advice"][:4]) for c in out["channels"]], [("forum", 3, 2, "keep"), ("email", 20, 0, "drop")])

    def test_margins(self):
        files = {"c.csv": "customer_id,plan,paid,seats\na,pro,100,2\nb,pro,100,1\nf,free,0,1\n",
                 "u.csv": "customer_id,model,input_tokens,output_tokens,cached_input_tokens,actions,status\na,m,1000000,1000000,0,10,\na,m,0,1000000,0,1,retry\nb,m,5000000,8000000,10000000,40,\nf,m,1000000,0,0,5,\nz,m,1,1,0,1,\n",
                 "r.json": json.dumps({"models": {"m": {"input": 2, "output": 10, "cached_input": 0.2}}, "payment_percent": 3, "payment_fixed": 0}),
                 "p.json": json.dumps([{"name": "Seats", "per_seat": 60}, {"name": "Mixed", "per_customer": 50, "included_actions": 10, "per_extra_action": 2}])}
        out = run("ai-pricing-margins/scripts/margins.py", files, "c.csv", "u.csv", "r.json", "--plans", "p.json")
        # a costs 2+10+10=22, b 10+80+2=92, f 2. Fees are 3 each. Profit: 75, 5, -2 = 78 of 200.
        self.assertEqual(out["overall"], {"revenue": 200, "profit": 78, "margin": 0.39, "paying_customers_you_lose_money_on": 0})
        pro = next(x for x in out["plans"] if x["plan"] == "pro")
        # 114 for 50 actions is 2.28 each, and 100 x 0.3 - 3 = 27 is left to spend: 11 actions.
        self.assertEqual((pro["cost_per_action"], pro["actions_a_month_at_target"], out["failed_and_retried_cost"], out["free_users_cost"]), (2.28, 11, 10, 2))
        self.assertEqual(out["usage_for_unknown_customers"], ["z"])
        today, seats, mixed = out["price_tests"]
        # Three times the usage: a 66, b 276, f 6. 200 - 6 - 348 = -154
        self.assertEqual((today["usage_x3"]["profit"], today["usage_x3"]["paying_customers_you_lose_money_on"]), (-154, 1))
        self.assertEqual((seats["today"]["revenue"], seats["bills"]), (180, {"pay_more": 1, "pay_less": 1, "largest_rise": 20}))
        self.assertEqual((mixed["today"]["revenue"], mixed["usage_x3"]["revenue"]), (50 + 110, 50 + 40 + 50 + 220))

    def test_evals(self):
        s = "ai-feature-evals/scripts/evals.py"
        cases = [{"id": f"c{i}", "group": "g", "critical": i == 0, "must": [{"type": "contains", "value": "yes"}]} for i in range(24)]
        jl = lambda rows: "\n".join(json.dumps(r) for r in rows)
        outs = [{"id": f"c{i}", "version": v, "output": "Yes" if v == "v2" or i < 18 else "no", "cost": .01, "ms": 100} for i in range(24) for v in ("v1", "v2")]
        done = [{"id": o["id"], "version": o["version"], "pass": o["output"] == "Yes", "cost": .01, "ms": 100} for o in outs]
        out = run(s, {"c": jl(cases), "r": jl(done)}, "compare", "c", "r", "--old", "v1", "--new", "v2")
        # 6 fixed and 0 broken: 2 / 2^6 = 0.031
        self.assertEqual((out["verdict"], len(out["fixed"]), out["chance_this_is_luck"]), ("Ship", 6, 0.031))
        flaky = done + [{"id": "c0", "version": "v2", "pass": True}, {"id": "c0", "version": "v2", "pass": False}]
        out = run(s, {"c": jl(cases), "r": jl(flaky)}, "compare", "c", "r", "--old", "v1", "--new", "v2")
        self.assertEqual((out["verdict"], out["critical_sometimes_failing"]), ("Don't ship", ["c0"]))
        marks = lambda no: "id,pass\n" + "".join(f"{i},{'no' if i in no else 'yes'}\n" for i in range(10))
        out = run(s, {"h": marks([1, 2, 3]), "g": marks([1, 2, 3, 4])}, "agree", "h", "g")
        self.assertEqual((out["agreement"], out["grader_too_hard_on"], out["verdict"]), (0.9, ["4"], "Good enough to use"))
        out = run(s, {"h": marks([1, 2, 3]), "g": marks([1, 2])}, "agree", "h", "g")
        self.assertEqual((out["grader_too_soft_on"], out["verdict"][:5]), (["3"], "Close"))

    def test_eval_checks(self):
        case = {"id": "a", "judge": True, "must": [{"type": "json_keys", "value": ["x"]}, {"type": "max_chars", "value": 20}, {"type": "not_contains", "value": "sorry"}]}
        files = {"c": json.dumps(case), "o": json.dumps({"id": "a", "version": "v1", "output": '{"x": 1}'}) + "\n" + json.dumps({"id": "a", "version": "v2", "output": "Sorry, I can't help with that"})}
        with tempfile.TemporaryDirectory() as folder:
            for n, t in files.items():
                Path(folder, n).write_text(t, encoding="utf-8")
            r = subprocess.run([sys.executable, str(SKILLS / "ai-feature-evals/scripts/evals.py"), "check", "c", "o"], cwd=folder, capture_output=True, text=True)
        one, two = (json.loads(x) for x in r.stdout.strip().split("\n"))
        self.assertIsNone(one["pass"])
        self.assertEqual((two["pass"], two["why"].count(";")), (False, 2))

    def test_email_samples_are_clean(self):
        """Every sample sequence passes, every copy of the tester is the same, and removing the stop rules is noticed."""
        shared = (SKILLS.parent / "shared/test_emails.py").read_bytes()
        found = sorted(SKILLS.glob("*/scripts/test_emails.py"))
        self.assertEqual(len(found), 13)
        for script in found:
            name = script.parent.parent.name
            self.assertEqual(script.read_bytes(), shared, name)
            seq, people = ((script.parent.parent / "assets" / f).read_text(encoding="utf-8") for f in ("sample-sequence.json", "test-customers.json"))
            out = run(f"{name}/scripts/test_emails.py", {"s.json": seq, "c.json": people}, "s.json", "c.json")
            self.assertTrue(out["ready"], (name, out["text_problems"], out["nobody_tested_these"]))
            broken = json.loads(seq)
            for e in broken["emails"]:
                e["stop_if"], e["not_if"] = [], []
            self.assertGreater(run(f"{name}/scripts/test_emails.py", {"s.json": json.dumps(broken), "c.json": people}, "s.json", "c.json")["customers_with_problems"], 0, name)

    def test_email_text(self):
        seq = {"facts": {"a": "$4,800, due March 3", "g": "14 days"}, "per_customer": ["first_name"], "emails": [{"id": "x", "subject": "Hi!", "after": "s", "day": 0, "marketing": True, "body": "We miss you {{first_name}}. $4,800 by March 3 or March 30, in 14-day steps. 20% off {{code}} [DATE]"}]}
        out = run("win-back-emails/scripts/test_emails.py", {"s": json.dumps(seq), "c": json.dumps([{"name": "a", "events": {"s": 0}}])}, "s", "c")
        self.assertEqual(sorted(out["text_problems"]["x"]), sorted(["placeholder nobody fills in: code", "a bracket left over from a draft", "not in your confirmed facts: March 30", "not in your confirmed facts: 20%", "pushy or empty phrase: we miss you", "marketing email with no unsubscribe link", "exclamation mark in the subject"]))

    def test_activation(self):
        s = SKILLS / "activation-metric"
        out = run("activation-metric/scripts/activation.py", {f: (s / "assets" / f"sample-{f}").read_text(encoding="utf-8") for f in ("customers.csv", "events.csv")}, "customers.csv", "events.csv", "--as-of", "2026-12-30")
        self.assertEqual({b["action"] for b in out["best_markers"]}, {"sent_report"})
        small = {"c": "customer_id,signed_up,left_at\na,2026-01-01,\nb,2026-01-01,2026-01-03\nc,2026-01-01,2026-02-01\nd,2026-12-01,\n", "e": "customer_id,event,at\na,x,2026-01-02\n"}
        out = run("activation-metric/scripts/activation.py", small, "c", "e", "--as-of", "2026-12-30", "--windows", "7", "--counts", "1")
        # b left before day 7, so only a and c are compared. d is too new.
        self.assertEqual((out["too_new_to_judge"], out["all"][0]["did_it"]["stayed"], out["all"][0]["did_not"]["left"], out["best_markers"]), (1, 1, 1, []))

    def test_money(self):
        out = run("annual-plan-emails/scripts/annual_plan.py", {}, "--monthly", "50", "--yearly", "500", "--months", "10.5")
        self.assertEqual((out["cash_per_customer_monthly"], out["difference_per_customer"], out["break_even_months"], out["mrr_change_per_customer"]), (525, -25, 10, -8.33))
        # At 10 paid months out of 12, yearly and monthly are equal, so the break-even churn gives the same cash.
        again = run("annual-plan-emails/scripts/annual_plan.py", {}, "--monthly", "50", "--yearly", "500", "--churn", str(out["break_even_monthly_churn"]))
        self.assertAlmostEqual(again["difference_per_customer"], 0, delta=.2)
        offer = "save-offers/scripts/offer_math.py"
        out = run(offer, {}, "discount", "--price", "100", "--off", "0.3", "--months", "3", "--margin", "0.8")
        self.assertEqual((out["given_away_per_person_who_would_have_stayed"], out["gained_per_real_save"], out["real_saves_needed_per_100"]), (90, 150, 38))
        self.assertTrue(run(offer, {}, "discount", "--price", "100", "--off", "0.9", "--months", "3", "--margin", "0.8")["never_pays_back"])
        self.assertIn("Can't tell", run(offer, {}, "result", "--offered", "50", "--offered-paying", "22", "--hidden", "50", "--hidden-paying", "18")["verdict"])

    def test_price_impact(self):
        rows = (SKILLS / "price-increase-emails/assets/sample-customers.csv").read_text(encoding="utf-8")
        out = run("price-increase-emails/scripts/price_impact.py", {"c.csv": rows}, "c.csv", "--today", "2026-12-30")
        # 176 to 236: 60 of 236 can go.
        self.assertEqual((out["price_goes_up"]["extra_a_month"], out["price_goes_up"]["can_lose_before_worse_off"], out["stays_the_same"]), (60, .254, 1))
        self.assertEqual((out["promised_the_old_price"], out["renew_before_notice_is_up"][0]["customer_id"], out["large_rises"]["customers"]), (["SAMPLE-4"], "SAMPLE-2", 1))

    def test_triage(self):
        rows = (SKILLS / "stripe-decline-codes/assets/sample-charges.csv").read_text(encoding="utf-8")
        out = run("stripe-decline-codes/scripts/triage.py", {"c.csv": rows}, "c.csv")
        self.assertEqual((out["groups"][0]["charges"], out["groups"][0]["amount"], out["without_a_useful_code"], out["bank_says_do_not_retry"]), (3, {"EUR": "49", "USD": "98"}, 1, ["SAMPLE-3"]))
        self.assertTrue(out["groups"][0]["retry"].startswith("Yes, but later"))

    def test_second_reader(self):
        s = SKILLS / "cancellation-reason-analysis/assets"
        out = run("cancellation-reason-analysis/scripts/check_themes.py", {f: (s / f).read_text(encoding="utf-8") for f in ("sample-answers.csv", "sample-themes.json", "sample-second-reader.json")}, "sample-answers.csv", "sample-themes.json", "--compare", "sample-second-reader.json")
        self.assertEqual((out["second_reader"]["same_themes"], out["second_reader"]["differences"][0]["id"]), (.857, "R8"))


if __name__ == "__main__":
    unittest.main()
