# Contributing to LASR

LASR is a working draft, and practical experience improves it most: a measure that broke something, a route around it that we missed, a layer boundary that didn't hold in a workshop.

## Give feedback

[Open an issue](https://github.com/Nextron-Labs/LASR/issues/new/choose) and pick a form:

- **Measure:** one is wrong, outdated, missing or wrongly marked as high leverage. The button "Suggest a change" on the [interactive map](https://labs.nextron-systems.com/LASR/) opens this form for the measure you're looking at.
- **Model or workshop:** layers, strategies, the poster, the template, or how a workshop went.

**Don't post confidential details.** Issues are public. Leave out names of customers, systems and people, and describe an incident only if it is public or you are allowed to share it.

## Change a measure

1. Edit the layer's file in `model/measures/`. The [measure guide](model/measures/README.md) describes the fields and the writing rules.
2. Check it: `python3 tools/build_site.py --check`
3. Look at it: run `python3 tools/build_site.py`, then open `site/index.html`.
4. Rebuild the workshop template: `python3 tools/build_workshop.py`. It needs `openpyxl`. If you can't install it, say so in the pull request.

The rules that matter most:

- **Say what remains and how to get around it.** No measure removes everything.
- **No invented numbers.** Effect sizes and percentages need a public source.
- **Cases need a public source.** Don't commit a case before its source has agreed to publication. Git history keeps it, even after the line is deleted.
- **High leverage is strict.** A measure needs at least two of the four criteria, and one of them has to be "Removes a class" or "Holds against persistence".

## Change the model

Layers, strategies and the ideas in the matrix live in `model/lasr.toml`. After a change, run `python3 tools/build.py`. It regenerates the poster, the banners and the tables. Please open an issue before you add, merge or rename a layer, because that touches almost every page.

## License

By contributing, you agree that your contribution is published under the [MIT License](LICENSE).
