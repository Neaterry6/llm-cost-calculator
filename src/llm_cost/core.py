import json, math, re
# USD per 1M tokens (input, output) — edit via --pricing file; prices change, verify with provider.
PRICING={
 "gpt-4o-mini":(0.15,0.60),"gpt-4o":(2.50,10.00),
 "claude-3-5-sonnet":(3.00,15.00),"claude-3-5-haiku":(0.80,4.00),
 "gemini-1.5-flash":(0.075,0.30),"gemini-1.5-pro":(1.25,5.00),
 "llama-3.1-70b":(0.59,0.79),"mistral-large":(2.00,6.00),
}
def estimate_tokens(text):
    if not text: return 0
    words=len(re.findall(r"\S+",text)); chars=len(text)
    return max(1, math.ceil(max(chars/4, words*1.33)))
def load_pricing(path=None):
    table=dict(PRICING)
    if path:
        for k,v in json.loads(open(path).read()).items():
            table[k]=(float(v["input"]),float(v["output"])) if isinstance(v,dict) else (float(v[0]),float(v[1]))
    return table
def cost(model,input_tokens,output_tokens,pricing=None):
    table=pricing or PRICING
    if model not in table: raise ValueError(f"unknown model {model!r}; known: {', '.join(sorted(table))}")
    pin,pout=table[model]
    return input_tokens/1e6*pin + output_tokens/1e6*pout
def batch_cost(rows,model,pricing=None):
    total_in=total_out=0; total=0.0
    for row in rows:
        i=row.get("input_tokens", estimate_tokens(row.get("input","") or row.get("prompt","")))
        o=row.get("output_tokens", estimate_tokens(row.get("output","")))
        total_in+=i; total_out+=o; total+=cost(model,i,o,pricing)
    return {"requests":len(rows),"input_tokens":total_in,"output_tokens":total_out,"cost_usd":round(total,6)}
