# Recommendation note: appointment attendance

**Scope.** 903 valid synthetic appointments (97 of 1,000 raw rows excluded, see data_quality_log.csv).
Attendance rate = attended / (attended + no-show) = **83.2%** (denominator 790).
Cancelled and rescheduled visits (113) are reported separately and not counted as missed.

## What the data suggests (group level only)
- **Lead time:** highest *0-3 days* (92%, n=252), lowest *15+ days* (72%, n=164).
- **Time of day:** highest *Morning 09-12* (87%, n=267), lowest *Late 15-17* (76%, n=123).
- **Appointment type:** highest *business license* (92%, n=52), lowest *vaccination* (77%, n=99) (groups under 30 excluded from this comparison).
- **Dominance check:** the largest type is general service (40% of the denominator); removing it shifts the overall rate by -1.1 points.

## Operational questions
1. Would an extra reminder help for bookings made far ahead (15+ days)?
2. Can late-day slots get a stronger reminder or be used for lower-impact services?
3. What is different about the lowest-attendance appointment type (documents, travel, waiting time)?
4. Can cancellations/reschedules be tracked separately and the freed slots re-offered?

## Caveats
- Data is synthetic; patterns show the method, not facts about a real population.
- Differences are associations, not causes.
- Groups with n < 30 are flagged and not interpreted; margin_of_error is approximate.
- Excluded rows (duplicates, impossible dates, missing/contradictory outcomes) may affect the rates.
- Slash dates were assumed day-first; the 120-day limit and 08:00-16:59 opening hours are assumptions.
- No person-level conclusions; identifiers were not used in any output.
