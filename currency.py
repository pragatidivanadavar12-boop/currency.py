def inr_to_usd(currency):
    return currency/98
def usd_to_inr(currency):
    return currency*98
if __name__=="__main__":
    currency=int(input("enter indian currency:"))
    usd=inr_to_usd(currency)
    print("USD Dollars:",usd)
    usd1=int(input("enter dollars amount"))
    cur=usd_to_inr(currency)
    print("indian ruppes:",cur)
