import json,hashlib,sys,re
def check(c):
    issues=[]
    if not c.get("claim"): issues.append("missing claim")
    has_amount=c.get("amount") is not None
    if has_amount and not c.get("payee"): issues.append("amount without exact payee")
    if c.get("payee") and not has_amount: issues.append("payee without exact amount")
    if not c.get("sources"): issues.append("unsupported: no sources")
    if c.get("contributor")==c.get("reviewer") and c.get("reviewer"): issues.append("reviewer==contributor")
    if re.search(r"guaranteed|risk.free|will earn",c.get("claim",""),re.I): issues.append("income/token promise language")
    verdict="FAIL" if any("reviewer" in i or "promise" in i for i in issues) else ("CONDITIONAL" if issues else "PASS")
    receipt=hashlib.sha256(json.dumps(c,sort_keys=True).encode()).hexdigest()[:16]
    return {"verdict":verdict,"issues":issues,"receipt":receipt,"human_signoff_required":has_amount}
if __name__=="__main__":
    print(json.dumps(check(json.load(open(sys.argv[1]))),indent=2))

def verify_receipt(r):
    """ORACLE invariants mirror."""
    issues=[]
    if r.get("contributor_id") and r.get("contributor_id")==r.get("reviewer_id"): issues.append("ReviewerMatchesContributor")
    if r.get("checker_id") and r.get("checker_id") in (r.get("contributor_id"),r.get("reviewer_id")): issues.append("CheckerNotSeparate")
    if bool(r.get("amount_exact"))!=bool(r.get("payee")): issues.append("AmountPayeeMismatch")
    if (r.get("amount_exact") or r.get("payee")) and not r.get("human_signed_off"): issues.append("MissingHumanSignOffForPayout")
    if r.get("deletes_real_data"): issues.append("ForbiddenDataDeletion")
    if not str(r.get("receipt_hash","")).strip(): issues.append("EmptyReceiptHash")
    return {"verdict":"FAIL" if issues else "PASS","issues":issues}
