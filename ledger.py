"""Two years of made-up statements in the banks' own CSV layouts."""
import datetime, os, random


def write(folder):
    r = random.Random(7); os.makedirs(folder, exist_ok=True); balance, months, d = 9000.0, [], datetime.date.today().replace(day=1)
    for _ in range(24): d = (d - datetime.timedelta(days=1)).replace(day=1); months.append(d)
    owed = 0.0
    for m in reversed(months):
        lines, card = [], []
        for day, who, amount in [(1, "MAPLE COURT APARTMENTS RENT WEB PMTS", -1850), (3, "EXAMPLE CORP PAYROLL PPD ID: 9000000001", 2610.4), (7, "CITY ELECTRIC AUTOPAY", -round(r.uniform(60, 140), 2)),
                                 (15, "AMEX EPAYMENT ACH PMT", -owed), (17, "EXAMPLE CORP PAYROLL PPD ID: 9000000001", 2610.4)]:
            if amount: balance += amount; lines.append(f"{'CREDIT' if amount > 0 else 'DEBIT'},{m.replace(day=day):%m/%d/%Y},{who},{amount:.2f},{'ACH_CREDIT' if amount > 0 else 'ACH_DEBIT'},{balance:.2f},")
        open(f"{folder}/Chase0001_Activity_{m:%Y%m}.CSV", "w").write("Details,Posting Date,Description,Amount,Type,Balance,Check or Slip #\n" + "\n".join(reversed(lines)) + "\n")
        if owed: card.append((15, "AUTOPAY PAYMENT - THANK YOU", -owed, "Payment"))
        spent = 0.0
        for _ in range(28):
            who, kind, top = r.choice([("UBER EATS", "Restaurant", 60), ("WHOLE FOODS MARKET", "Groceries", 120), ("AMAZON.COM", "Merchandise", 90), ("咖啡 留白 ☕️", "Restaurant", 9), ("O'BRIEN & SONS, \"HARDWARE\"", "Merchandise", 45)])
            a = round(r.uniform(4, top), 2); spent += a; card.append((r.randint(1, 28), who, a, kind))
        owed = round(spent, 2); card.sort(reverse=True)
        open(f"{folder}/amex_activity_{m:%Y%m}.csv", "w").write("Date,Description,Amount,Category\n" + "\n".join(f'{m.replace(day=d):%m/%d/%Y},"{w.replace(chr(34), chr(34) * 2)}",{a:.2f},{k}' for d, w, a, k in card) + "\n")
