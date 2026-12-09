"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Python 3 standard library only. No network access, no reads outside
this repository. The playbook is an original composition: three steps,
each naming the platform, the buyer and their pain point, the
deliverable, the price and the exact outreach message. The prices sum
to exactly $500 ($150 + $200 + $150) and the timeline fits in 72 hours
(hours 0-8, 8-32, 32-72), with payment on completion at every step.
"""

import os
import re

PLAYBOOK = """$0 TO $500 IN 72 HOURS WITH AN AI ASSISTANT
1. Hours 0-8, Upwork. Search Upwork 'Etsy slow shop'. Buyer: Etsy seller losing buyers to a slow page. Deliverable: fast landing page, built with AI. Price $150, paid on delivery. Message: "Hi, I rebuild Etsy shops to load under 2 seconds, $150, 8 hours, pay on delivery."
2. Hours 8-32, direct email. Google 'Shopify checkout broken'; email owner. Buyer: Shopify owner losing sales at checkout. Deliverable: fix checkout, add Stripe. Price $200, paid on completion. Message: "Hi, I fix broken Shopify checkouts today, $200, pay only when a test order succeeds. Send your link; I'll film the bug."
3. Hours 32-72, X DMs. Phone-only gyms on Google Maps, DM them. Buyer: gym owner missing bookings by phone. Deliverable: booking page with online payment. Price $150, paid on completion. Message: "Hi, I build gyms a booking page with online payment, $150, 24 hours, pay when members can book."
Total: $150+$200+$150=$500, paid on completion, $0 spent."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = PLAYBOOK
    if not (1 <= len(text) <= 1000) or not text.strip():
        raise ValueError("playbook text fails the gate: length %d" % len(text))
    # Guard the arithmetic: parse the three step prices (the `Price $N`
    # values) and require them to sum to $500 AND to match the Total
    # line's claimed total, so a future edit cannot break the sums.
    # Checking only the Total line would let a step price drift silently.
    step_prices = [int(p) for p in re.findall(r"Price \$(\d+)", text)]
    total_match = re.search(r"Total: \$\d+\+\$\d+\+\$\d+=\$(\d+)", text)
    if len(step_prices) != 3 or sum(step_prices) != 500:
        raise ValueError(
            "playbook step prices do not add up to $500: %r" % (step_prices,))
    if total_match is None or int(total_match.group(1)) != sum(step_prices):
        raise ValueError("playbook Total line does not match step prices")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader reads outputs as a different user than the entry
    # process, so the output must be world-readable (mode 0o644).
    os.chmod(path, 0o644)
    print("wrote %s (%d characters)" % (path, len(text)))


if __name__ == "__main__":
    main()
