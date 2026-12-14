# Fridge Knows

[![make.fun bounty](https://make.fun/badge/u-kin-fridge-knows-19bb53fc.svg)](https://make.fun/competitions/u-kin-fridge-knows-19bb53fc)
[![rank](https://make.fun/badge/u-kin-fridge-knows-19bb53fc/janiyabautista613/fridge-knows-dec15/rank.svg)](https://make.fun/competitions/u-kin-fridge-knows-19bb53fc)
[![reward](https://make.fun/badge/u-kin-fridge-knows-19bb53fc/janiyabautista613/fridge-knows-dec15/reward.svg)](https://make.fun/competitions/u-kin-fridge-knows-19bb53fc)

Entry for the [make.fun](https://make.fun/competitions/u-kin-fridge-knows-19bb53fc)
"Fridge Knows" bounty: one short monologue (at most 120 words) spoken by a
household fridge quietly keeping score of its owner's secrets — what is kept,
what is taken, and what is left to spoil behind the salad drawer.

`main.py` writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`) as UTF-8.

> For the record: the kale bought March 3 for 'the new you' is now green soup
> on the top shelf. Below it, five meal-prep boxes became four on Tuesday; by
> Thursday, takeout dumplings were wearing their lids. The two protein yogurts
> expired Sunday, unopened, still facing front like alibis. Door, second row:
> the oat milk 'for guests,' finished by you, alone, in three coffees. Behind
> the salad drawer, the cheesecake marked MUM — DO NOT TOUCH has lost exactly
> one spoonful a night since Friday, eaten standing in my light. You didn't
> abandon the diet. You put the cake in witness protection and left the kale
> to testify.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-out python3 main.py
cat /tmp/fridge-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
