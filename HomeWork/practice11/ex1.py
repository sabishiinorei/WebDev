for days_28 in range(13):
    for days_30 in range(13):
        for days_31 in range(13):
            total_days = days_28 * 28 + days_30 * 30 + days_31 * 31
            if total_days == 365:
                print(
                    f"28 дн.: {days_28} | "
                    f"30 дн.: {days_30} | "
                    f"31 дн.: {days_31}"
                )