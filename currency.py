def inr_to_usd(currency):
    return currency/98
if __name__=="__main__":
    currency=int(input("enter indian currency:"))
    usd=inr_to_usd(currency)
    print("USD Dollars:",usd)
