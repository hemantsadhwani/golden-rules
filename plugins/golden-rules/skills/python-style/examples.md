# Before and after

Each "before" has the shape of real code we wrote. Each "after" does the same job.

## A tuple used as a record (rule 7)

Before. The reader must remember what position 2 and position 3 mean.

```python
best = (own, len(words), -order, name, phrase)
...
evidence[f"metric:{best[2]}"] = f"matched {best[3]!r}"
```

After.

```python
@dataclass
class MetricMatch:
    is_own_phrase: bool
    word_count: int
    yaml_order: int
    name: str
    phrase: str

best = MetricMatch(own, len(words), order, name, phrase)
...
evidence[f"metric:{best.name}"] = f"matched {best.phrase!r}"
```

## A comprehension doing three jobs (rule 8)

Before.

```python
explained |= {w for a in ambiguous if metric in a["options"]
              for p in a["phrases"] for w in tokens(p) if w in question_words}
```

After.

```python
def words_of_phrases_for(metric: str, ambiguous: list[dict]) -> set[str]:
    """Every word in the phrases of the ambiguous groups that offer this metric."""
    words = set()
    for group in ambiguous:
        if metric in group["options"]:
            for phrase in group["phrases"]:
                words.update(tokens(phrase))
    return words

explained |= words_of_phrases_for(metric, ambiguous) & question_words
```

## A conditional inside a conditional (rule 9)

Before.

```python
anchor = (nodes[f"metric:{metrics[0]}"]["table"] if metrics else
          min(hits, key=lambda t: (-hits[t], t)) if hits
          else candidate_tables[0])
```

After.

```python
def pick_anchor_table(metrics, hits, candidate_tables, nodes) -> str:
    """The table the join path starts from: the metric's table, else the best word match."""
    if metrics:
        return nodes[f"metric:{metrics[0]}"]["table"]
    if hits:
        return min(hits, key=lambda table: (-hits[table], table))
    return candidate_tables[0]
```

## An assignment inside a generator (rule 10)

Before.

```python
hit = next((p for p in phrases if (pt := set(tokens(p))) and pt <= question_words), None)
```

After.

```python
def first_phrase_inside(phrases: list[str], question_words: set[str]) -> str | None:
    """The first phrase whose words all appear in the question."""
    for phrase in phrases:
        phrase_words = set(tokens(phrase))
        if phrase_words and phrase_words <= question_words:
            return phrase
    return None
```

## Unrelated values on one line (rule 11)

Before.

```python
text, answered, hits = shown(answer), answer.status == "answered", []
```

After.

```python
text = shown(answer)
answered = answer.status == "answered"
hits = []
```

## Routes defined inside one long function (rule 2)

Before. One 400-line function holds every route, so no route can be read or tested alone.

```python
def create_app(...) -> FastAPI:
    api = FastAPI(...)

    def signed_in(request): ...

    @api.get("/healthz")
    async def healthz(): ...

    @api.post("/api/ask")
    async def ask(...): ...
    # ...and thirty more routes
    return api
```

After. Each group of routes is a module with its own router. `create_app` only joins them.

```python
# routes/health.py
router = APIRouter()

@router.get("/healthz")
async def healthz() -> dict[str, bool]:
    return {"ok": True}

# service.py
def create_app(settings: Settings) -> FastAPI:
    api = FastAPI(title=settings.title)
    api.state.settings = settings
    api.include_router(health.router)
    api.include_router(ask.router)
    return api
```

Shared things, such as the signed-in user, come in through `Depends(...)`, not through closure.
