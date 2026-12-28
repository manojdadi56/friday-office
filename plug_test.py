"""Does the checker still answer in the form that the writer expects?"""
import json, sys
promise = json.load(open("promise.json"))
answer = json.load(open("answer.json"))
kind = {int: "integer", str: "string"}
bad = [f"{k} should be {t}, is {kind.get(type(answer.get(k)), 'missing')}"
       for k, t in promise.items() if kind.get(type(answer.get(k))) != t]
print("\n".join(bad) or "The plug fits.")
sys.exit(bool(bad))
