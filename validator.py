SUPPORTED_CURRENCIES = {"USD", "EUR", "GBP", "NGN", "CAD"}

def validate_transfer(amount, currency):
    if currency not in SUPPORTED_CURRENCIES:
        return {"valid": False, "reason": f"Unsupported currency: {currency}"}
    if amount <= 0:
        return {"valid": False, "reason": "Transfer amount must be positive"}
    return {"Valid": True, "amount": round(float(amount), 2), "currency": currency}
