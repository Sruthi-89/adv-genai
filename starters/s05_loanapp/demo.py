"""Run from inside mywork with:  uv run python -m loanapp.demo"""

from loanapp import load_settings, make_product, total_emi

if __name__ == "__main__":
    settings = load_settings()
    print(settings)
    home = make_product("home")
    personal = make_product("personal", annual_rate=12.5)
    for product in [home, personal]:
        print(product.describe(), "| fee on 5,00,000:", product.processing_fee(500000))
    emis = [home.emi(1000000, 240), personal.emi(100000, 36)]
    print("EMIs:", emis, "| total:", round(total_emi(*emis), 2))
