# Contributing

Ideas and fixes are welcome. For anything bigger than a small fix, open an issue first so we can agree on the approach.

## Where things live

| Folder | What it holds | Edit it? |
| --- | --- | --- |
| `skills/` | One folder per skill | Yes |
| `workflows/` | One folder per workflow | Yes |
| `scripts/catalog.json` | Which plugin each skill and workflow belongs to | Yes |
| `plugins/`, `zips/`, `.claude-plugin/` | Built from the folders above | No, run the build |

After any change:

```bash
python3 scripts/build.py
python3 scripts/build.py --check
```

## What a good skill looks like

- The description says what it does and when to use it, in words people actually say
- It names when **not** to use it, and which skill fits better
- It asks for what is missing instead of guessing
- It names the job, not a product: "your work tracker", not a brand
- It drafts, and a person decides. Nothing is sent, posted or created without a yes

## House rules

- **No company names.** That covers employers, clients, vendors and examples. Use a generic example, such as "a CRM migration".
- **No private details:** internal links, file IDs, channel names, project codes or real people.
- **Credit your sources.** Name the author and the work, and write everything in your own words.
- No em dashes.
- A skill that mentions one from another plugin adds "if it is installed". A workflow uses only skills from its own plugin.
