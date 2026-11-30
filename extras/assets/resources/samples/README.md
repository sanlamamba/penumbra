# halo

Retry, backoff and timeouts for **asyncio**, in one small module.

> Every call gets a *bounded* number of attempts and a jittered delay,
> so a flaky service never sees your workers retry in lockstep.

## Install

```sh
pip install halo-retry
```

## Usage

```python
from halo import Backoff, with_retry

policy = Backoff(base=0.2, attempts=5)
user = await with_retry(lambda: api.get_user(42), policy)
```

| Option     | Default | Meaning                 |
| ---------- | ------- | ----------------------- |
| `base`     | `0.2`   | first delay, in seconds |
| `attempts` | `5`     | tries before giving up  |

- [x] exponential backoff with full jitter
- [ ] per-exception policies, see [the roadmap](docs/roadmap.md)

---

MIT licensed. See [LICENSE](LICENSE).
