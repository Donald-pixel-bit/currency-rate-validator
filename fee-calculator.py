from validator import validate_transfer

def calculate_transfer_fee(amount, currency):
    check = validate_transfer(amount, currency)
    if not check["valid"]:
        return check
    rate = 0.015 if amount < 1000 else 0.008
    fee = round(amount * rate, 2)
    return {
        "valid": True,
        "currency": currency,
        "amount": check["amount"],
        "fee": fee,
        "total_debit": round(check["amount"] + fee, 2),
    }
