"""An ETH call for tomorrow that stakes everything on one line.

Rewritten for the make.fun bounty ETH Tomorrow: Sharpest
Price Call Wins, this entry refuses the usual forecast
fog. It picks a direction, higher, and it names the one
catalyst it is actually trading on, ETF inflows coming
back after the rate decision, instead of listing five
possible drivers so that one of them is bound to fit.
Most importantly it publishes its own executioner: an
hourly close below a precise floor kills the call, no
reinterpretation allowed. Sharpness here is not bravado
about the target; it is the willingness to be wrong in
public, at a stated price, on a stated timeframe.
"""

import re
from pathlib import Path

ENTRY = "ETH pushes higher toward $3,450 tomorrow as ETF inflows return after the rate decision, and the call dies on an hourly close below $3,180."


def dollar_figures_in_reading_order(text: str) -> list[float]:
    """Extract every dollar figure from the sentence, in order.

    Pulling the numbers out with a pattern, rather than
    hard-coding what they should be, lets the checks below
    reason about the call as written: the first figure is
    the target the call aims at, the second is the floor
    that invalidates it, and their order is the argument.
    """
    raw = re.findall(r"\$([\d,]+)", text)
    return [float(item.replace(",", "")) for item in raw]


def spread_between_target_and_floor(text: str) -> float:
    """Return the distance between the target and the floor.

    A sensible call leaves real room between where it wants
    price to go and where it admits defeat, so computing
    that gap from the extracted figures guards against a
    sentence whose two numbers secretly contradict it.
    """
    figures = dollar_figures_in_reading_order(text)
    if len(figures) != 2:
        return 0.0
    return figures[0] - figures[1]


def catalyst_is_a_single_named_event(text: str) -> bool:
    """Confirm the catalyst is the returning ETF inflow.

    The sentence trades on exactly one driver, inflows
    resuming after the rate decision, and this helper pins
    both halves of that driver so a vaguer catalyst cannot
    be swapped in without the program noticing the change.
    """
    lowered = text.lower()
    return "etf inflows return" in lowered and "rate decision" in lowered


def no_hedge_words_anywhere(text: str) -> bool:
    """Confirm the sentence contains no escape-hatch wording.

    Words like maybe or perhaps would quietly refund the
    risk the call is supposed to take, so scanning for a
    small list of hedges keeps the prediction falsifiable
    and therefore worth judging as a sharp call at all.
    """
    lowered = text.lower()
    return all(word not in lowered for word in ("maybe", "perhaps", "might", "could"))


def timeframe_is_tomorrow_and_hourly(text: str) -> bool:
    """Confirm both timeframes the call commits to are stated.

    Tomorrow bounds the prediction itself while the hourly
    close bounds the invalidation check, and keeping both
    words present stops the call from drifting into an
    open-ended opinion that can never be settled.
    """
    lowered = text.lower()
    return "tomorrow" in lowered and "hourly close" in lowered


def main() -> None:
    figures = dollar_figures_in_reading_order(ENTRY)
    assert len(figures) == 2, figures
    assert spread_between_target_and_floor(ENTRY) > 0, "floor must sit below target"
    assert catalyst_is_a_single_named_event(ENTRY), "catalyst must stay the ETF inflow"
    assert timeframe_is_tomorrow_and_hourly(ENTRY), "both timeframes must be stated"
    assert no_hedge_words_anywhere(ENTRY), "call must contain no hedging language"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
