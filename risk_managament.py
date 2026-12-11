import logging                                        # write every action to a log file

MAX_POSITION_EUR = 2_000                              # default hard cap per order
MAX_DAILY_LOSS = -0.02                                # default: stop trading after a 2% daily loss
logging.basicConfig(filename="bot.log", level=logging.INFO)  # persistent audit trail

def safe_to_trade(order_value: float, day_pnl_pct: float, killswitch_file: str = "STOP",
                  max_position_eur: float = MAX_POSITION_EUR, max_daily_loss: float = MAX_DAILY_LOSS) -> bool:  # limits default to the constants above
    """order_value: order size in EUR (sign ignored); day_pnl_pct: today's P&L as a fraction (-0.02 = -2%); returns True if the order may be sent."""
    import os                                         # file system check
    if os.path.exists(killswitch_file):               # create a file named STOP to halt the bot instantly
        logging.warning("kill switch active")         # record why we refused
        return False
    if abs(order_value) > max_position_eur:           # oversized order: probably a bug
        logging.error("order too large: %s", order_value)
        return False
    if day_pnl_pct <= max_daily_loss:                 # daily loss limit hit
        logging.warning("daily loss limit hit: %.2f%%", day_pnl_pct * 100)
        return False
    return True                                       # all checks passed