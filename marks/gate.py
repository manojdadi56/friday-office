"""Same letters, two versions. Which ones broke?  python marks/gate.py <new version>"""
import json, math, os, sys
old = json.load(open("marks/live.json")); new = json.load(open(f"marks/{sys.argv[1]}.json"))
broken = [k for k in old if old[k] and not new.get(k)]; fixed = [k for k in new if new[k] and not old.get(k)]
n, b = len(broken) + len(fixed), len(fixed)
luck = min(1, 2 * sum(math.comb(n, i) for i in range(min(b, n - b) + 1)) / 2 ** n) if n else 1
if not new: say = "STOP: no letter was tested"
elif set(new) != set(old): say = "STOP: not the same letters"
elif len(broken) > len(fixed) and luck < .05: say = "STOP: worse than the version that is live"
else: say = "GO"
report = f"letters tested: {len(new)}\nbroken: {len(broken)}   repaired: {len(fixed)}\njust luck: {luck:.0%}\n{say}\n"
print(report, end=""); open("report.txt", "w").write(report + "broken letters: " + ", ".join(broken) + "\n")
if "GITHUB_STEP_SUMMARY" in os.environ: open(os.environ["GITHUB_STEP_SUMMARY"], "a").write("## " + say + "\n\n" + report.replace("\n", "  \n"))
sys.exit(say != "GO")
