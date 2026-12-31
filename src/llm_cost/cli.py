import argparse, json, pathlib, sys
from .core import estimate_tokens, load_pricing, cost, batch_cost
def main(argv=None):
    ap=argparse.ArgumentParser(prog="llm-cost"); ap.add_argument("--pricing")
    sub=ap.add_subparsers(dest="cmd",required=True)
    sub.add_parser("models")
    e=sub.add_parser("estimate"); e.add_argument("file")
    c=sub.add_parser("calc"); c.add_argument("--model",required=True)
    c.add_argument("--input-tokens",type=int,default=0); c.add_argument("--output-tokens",type=int,default=0)
    c.add_argument("--requests-per-day",type=int,default=1)
    b=sub.add_parser("batch"); b.add_argument("file"); b.add_argument("--model",required=True)
    a=ap.parse_args(argv); pricing=load_pricing(a.pricing)
    if a.cmd=="models":
        for m,(i,o) in sorted(pricing.items()): print(f"{m:24} input ${i}/1M  output ${o}/1M")
    elif a.cmd=="estimate":
        text=pathlib.Path(a.file).read_text(); print(json.dumps({"chars":len(text),"estimated_tokens":estimate_tokens(text)}))
    elif a.cmd=="calc":
        per=cost(a.model,a.input_tokens,a.output_tokens,pricing)
        print(json.dumps({"model":a.model,"per_request_usd":round(per,6),
            "per_day_usd":round(per*a.requests_per_day,4),"per_month_usd":round(per*a.requests_per_day*30,2)},indent=2))
    else:
        rows=[json.loads(l) for l in pathlib.Path(a.file).read_text().splitlines() if l.strip()]
        print(json.dumps(batch_cost(rows,a.model,pricing),indent=2))
    return 0
if __name__=="__main__": sys.exit(main())
