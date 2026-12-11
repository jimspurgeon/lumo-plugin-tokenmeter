# lumo-plugin-tokenmeter

Token meter for [Lumo Code](https://proton.me/lumo):

- **Band above the prompt** with total tokens used, turn count, last-turn size and context
  window fill.
- **`pre_compact` hook** that archives the full transcript to
  `~/.lumo/archive/<session>.jsonl` right before Lumo Code compacts it — so nothing is ever
  lost to summarisation. (See also `sessions read` for what Lumo keeps itself.)

Archives go to `~/.lumo/archive`.

## Install

```sh
lumo plugin add github:jimspurgeon/lumo-plugin-tokenmeter
```

Then `/reload` (or restart).

MIT licensed. See LICENSE.
