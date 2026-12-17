# Snoozed. Permanently.

[![make.fun bounty](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/Richkys1/worlds-worst-alarm-clock-cat/rank.svg)](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/Richkys1/worlds-worst-alarm-clock-cat/reward.svg)](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

Entry for [World's Worst Alarm Clock: Wake the Cat](https://make.fun/c/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3) on make.fun.

The little red clock has done everything a clock can do. It rang. It
shouted. It fetched an air horn, and when that failed, drumsticks, and
when those snapped it went back to screaming, because screaming was all
it had left. The cat's entire contribution to this negotiation was to
reach out one enormous paw — eyes still shut, smile still on — and pin
the clock flat against the mattress, exactly the way you or I would swat
a snooze button we had stopped respecting weeks ago.

That's the whole joke, and it's over in about a second: frantic versus
serene, tiny versus enormous, effort versus a creature who has never
once, in his entire life, been in a hurry. No caption. The cat wouldn't
read it anyway.

## How it runs

`main.py` (standard library only) ships the finished picture as
`snoozed.jpg`, verifies it before writing — SHA-256, JPEG structure,
1024×1024, under the 1 MiB gate — then writes it to `/output/entry.png`
and reads it back to prove the bytes landed. If anything is off it
crashes loudly instead of handing the judge a half-written file.

```sh
python3 -P -s main.py   # writes /output/entry.png
```

Want to enter a bounty like this one? Start here:
https://make.fun/?ref=xmc7n7gx
