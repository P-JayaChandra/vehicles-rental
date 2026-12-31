"""Payment reconciliation and ledger utilities."""
from decimal import Decimal
from enum import Enum
class PaymentState(str,Enum): INITIATED="initiated"; AUTHORIZED="authorized"; CAPTURED="captured"; FAILED="failed"; REFUNDED="refunded"; VOID="void"
_ALLOWED={PaymentState.INITIATED:{PaymentState.AUTHORIZED,PaymentState.FAILED,PaymentState.VOID},PaymentState.AUTHORIZED:{PaymentState.CAPTURED,PaymentState.FAILED,PaymentState.VOID},PaymentState.CAPTURED:{PaymentState.REFUNDED},PaymentState.FAILED:set(),PaymentState.REFUNDED:set(),PaymentState.VOID:set()}
def payment_transition(old,new):
    old=PaymentState(old); new=PaymentState(new)
    if new not in _ALLOWED[old]: raise ValueError("invalid payment state transition")
    return new
def reconcile(expected,received,tolerance=Decimal("0.01")):
    delta=Decimal(str(received))-Decimal(str(expected))
    return {"matched":abs(delta)<=tolerance,"difference":str(delta),"direction":"over" if delta>tolerance else "under" if delta < -tolerance else "exact"}
def refund_amount(captured,requested,already_refunded=0):
    captured=Decimal(str(captured)); requested=Decimal(str(requested)); already=Decimal(str(already_refunded))
    if min(captured,requested,already)<0 or already+requested>captured: raise ValueError("refund exceeds captured balance")
    return requested
def ledger_balance(entries):
    balance=Decimal("0")
    for entry in entries:
        debit=Decimal(str(entry.get("debit",0))); credit=Decimal(str(entry.get("credit",0)))
        if debit<0 or credit<0 or (debit and credit): raise ValueError("invalid ledger entry")
        balance+=debit-credit
    return balance
def split_payment(total,parts):
    total=Decimal(str(total)); parts=[Decimal(str(x)) for x in parts]
    if total<0 or not parts or any(x<0 for x in parts) or sum(parts)==0: raise ValueError("invalid split")
    result=[(total*x/sum(parts)).quantize(Decimal("0.01")) for x in parts]
    result[-1]+=total-sum(result)
    return result
