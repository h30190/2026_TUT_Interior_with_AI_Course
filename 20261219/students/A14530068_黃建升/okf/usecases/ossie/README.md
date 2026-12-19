# Semantic model linkage

**This guide shows how to link OKF concepts to semantic models in two stages.**

An OKF concept can already say what a metric means, who approved it, and what to watch out for. It cannot say where that metric is computed, or name anything inside the artifact that computes it.

**Stage one** lets a concept point at a semantic model at a reviewed version, and lets prose address individual metrics and fields inside it. An agent given a stage one concept answers by naming a metric and the fields to group and filter by, using the model and the concept's prose.

**Stage two** adds a declared surface: the exact set of requests one metric accepts, so the agent picks from a written list instead of working it out. It applies per metric, and a metric without one stays open.

**In both stages the agent asks for a metric and fields, not a query**, using names from the model. Stage two only changes whether valid requests are derived from the model or listed in the concept.

Stage two builds on stage one without changing it, and most bundles will stop at stage one because a model usually has far more metrics than anyone will approve surfaces for.

---

## The spectrum

Business knowledge varies in rigor along two questions: **is there a specific number in question**, and **is it defined precisely enough to compute?**

| Position | Number? | Precise enough? | Example |
| :---- | :---- | :---- | :---- |
| **Business context** | No | n/a | Why we reorganised the sales regions; how we judge partner quality |
| **Described metric** | Yes | No | Health score blends product usage, ticket volume, and exec engagement |
| **Modeled metric** | Yes | Yes | NRR, computed over datasets and relationships a model states |

Agents fail most often on described metrics. Business context has no number to compute, so an agent just summarizes it. A modeled metric has a machine-readable definition, so an agent can use the model's field names directly and approved requests can be listed. A described metric sounds computable, so an agent tries anyway, invents the missing thresholds and joins, and returns a plausible number that cannot be verified and quietly disagrees with finance.

**The two stages are how a concept reaches the bottom row.** Stage one links to the model that computes the metric so prose is no longer its only specification, and stage two lists the approved requests against that model. OKF already handles the top row.

**It is not a quality ranking.** A good policy document is worth more than a hasty model, and position reflects only how precisely something can be stated. And **one bundle has to hold all three**, because the person asking usually does not know up front whether the answer is prose context or a modeled metric.

---

## At a glance

**Stage one. A concept points at a semantic model, at a reviewed version.**

```yaml
semantic_model: /domains/revenue/models/revenue.ossie.yaml
semantic_model_version: sha256:9f3c1a…
```

**Prose can then reference items inside the model**, by putting a `#` fragment on the path:

```markdown
Prefer [`net_revenue_retention`](/domains/revenue/models/revenue.ossie.yaml#metric:net_revenue_retention)
over raw expansion arithmetic; it already nets downgrades.

[`employee.full_name`](/domains/revenue/models/revenue.ossie.yaml#field:employee.full_name)
exists in the model and is closed to reporting under privacy policy PRV-4.
```

Stage one needs only those two frontmatter keys and the convention that a `#` fragment on a link names an entity inside the target file. One concept file can cover an entire model regardless of how many metrics it defines.

**Stage two adds a surface**: a concept naming one metric and listing every request that metric accepts.

```yaml
metric: net_revenue_retention
dimensions: [account.segment, account.region, account.industry, product.family,
             employee.team, date_dim.fiscal_quarter, date_dim.fiscal_year]
default_time_dimension: date_dim.fiscal_quarter
```

Only the listed dimensions are available for that metric; an agent picks from that list, and any other request is rejected. These three optional keys can be added to a stage one concept without changing existing fields.

## What it gives you

**Stage one:**

- **An agent can answer from the model, without writing a query.** Because a semantic model is machine-readable, an agent given the model and the concept's prose can request metrics and fields defined in the model without OKF listing every valid combination.
- **A concept can say where its metric is computed.** It points to the reviewed version of the semantic model that defines the metric, instead of a raw table or script.
- **Prose can cite precisely.** Prose can link directly to individual metrics or fields inside a model without creating a separate file for each one, which keeps large models practical to document.
- **Definition drift becomes detectable.** A `semantic_model_version` that no longer matches says the definition moved after the prose was approved.

**Stage two, on top of it:**

- **Valid requests are listed explicitly.** Choosing from an enumerated list is cheaper than deriving what the model allows, and much more likely to be correct.
- **Nothing is exposed by accident.** A bounded metric offers what its concept lists and nothing else, so adding fields to the model never widens what that metric can reach.
- **Invalid requests are rejected up front.** An unlisted dimension or an invented column fails validation instead of returning a plausible number.
- **The reasoning is recorded.** Consumers serve the concept's prose alongside the list, giving the agent the rationale for excluded fields and caveats on groupings that can still mislead.

## Why two stages

**Stage one stands on its own.** A model-backed concept with no surface puts a reviewed, versioned description of the model where an agent will find it, and the agent can answer from it.

**Stage two is strictly additive, and applies one metric at a time.** A stage one concept becomes a bounded one by gaining three keys, with no migration and no line rewritten. Consumers that don't know the keys ignore them, so the two can be adopted on different schedules, and a model can carry surfaces for six metrics and none for the other four hundred.

**They cost different amounts to review.** Stage one is one file for a whole model. Stage two is one file per metric, and the list inside it is a claim somebody has to check by hand against the model. Separating the two lets teams document a whole model cheaply before reviewing individual metrics.

---

# Stage one: linking a model

Stage one uses two optional frontmatter keys and a convention for `#` fragments, all within what the [OKF spec](../../SPEC.md) already allows. The examples below use Apache Ossie (incubating, formerly OSI), a semantic model interchange format; only the fragment kind names come from Ossie's object model. They follow Ossie `0.1.1`, the current release of its core spec.

## The model link

```yaml
type: Semantic Model
title: Revenue model
semantic_model: /domains/revenue/models/revenue.ossie.yaml
semantic_model_version: sha256:9f3c1a…
```

| Field | Use | Meaning |
| :---- | :---- | :---- |
| `semantic_model` | To be model-backed | Path to a semantic model artifact. It sits in the bundle like any other referenced file, and takes any path form the spec allows. |
| `semantic_model_version` | With `semantic_model` | Content hash of the model as reviewed, so a consumer can tell whether the definition has changed since anyone approved it. |

A concept with neither is an ordinary OKF concept and behaves exactly as it does today.

**A known limitation: one model per file.** Ossie's `semantic_model` is a **list**, so one file may hold several. `semantic_model` points to the file without selecting a model inside it, and fragments below only address entities within a single model. Model-backed concepts therefore assume one model per file; multi-model files must be split up.

**Why not reuse `resource`.** The spec defines `resource` as a URI for the underlying asset the concept describes, and for a concept whose subject is the model, that URI would serve. Keeping `semantic_model` separate says the target is a semantic model rather than a table or a script, and leaves `resource` free to name the queryable asset in stage two without rewriting existing fields.

**On `type`.** Nothing here keys off it. The spec keeps no central registry of type values, makes a fixed taxonomy a non-goal, and tells consumers to accept unknown types, so a consumer identifies a model-backed concept by the presence of `semantic_model`. As a convention only, `Semantic Model` suits a stage one concept and `Metric` suits a stage two one.

**When the hash no longer matches**, the prose remains useful context, but the model link is stale: fields may have been renamed or relationships changed since review, which cannot be detected from the concept alone. Consumers should treat a concept with a mismatched hash as read-only context and not compute against the linked model.

OKF does not define the model schema and does not generate queries. It assumes a system exists that can calculate a metric definition.

## Referring to a metric from prose

Concept prose needs a standard way to reference metrics, grouping fields, and related metrics in the model, so this guide uses an explicit fragment syntax.

### A fragment names an entity inside the target

**This goes one step past plain OKF addressing.** The spec decides what a link points to from its target with any `#fragment` removed, and defines a concept ID as the file path minus `.md`, so on its own the file is the smallest addressable unit. This guide adds one convention:

> A `#` fragment on a link target names an entity inside the target file, resolved in that file's own namespace.

**For a semantic model, the fragment names the kind of thing it points at.**

```text
#<kind>:<name>
```

```markdown
[`net_revenue_retention`](/domains/revenue/models/revenue.ossie.yaml#metric:net_revenue_retention)
[`account.segment`](/domains/revenue/models/revenue.ossie.yaml#field:account.segment)
[the account table](/domains/revenue/models/revenue.ossie.yaml#dataset:account)
```

The five kinds are Ossie's five named objects.

| Kind | Name is | Example |
| :---- | :---- | :---- |
| `model` | A model name | `#model:revenue` |
| `dataset` | A dataset name | `#dataset:account` |
| `field` | `<dataset>.<field>` | `#field:account.segment` |
| `relationship` | A relationship name | `#relationship:account_to_owner` |
| `metric` | A metric name | `#metric:arr` |

**`field` covers dimensions, measures, and join keys alike**, because Ossie draws no structural line between them. All three are fields on a dataset. The optional `dimension` block carries only `is_time`; using it to mark grouping fields is a convention, not something the schema enforces.

The kind tag is what makes the name unambiguous. A bare `account` could be a dataset, a relationship, or a metric, since each kind has its own namespace and nothing stops a name appearing in more than one. The tag says which to look in, and it fixes how many dot-separated parts to expect, which the parts themselves cannot carry.

**Names need to be link-safe.** Ossie does not restrict the characters in a name, but this syntax assumes names without dots, as Ossie's own `dataset.field` expressions already do; a dot inside a name makes `#field:a.b.c` ambiguous. Any other character that is not allowed in a URL fragment, such as a space or a parenthesis, is percent-encoded.

This guide uses only these five kinds. A new kind helps only the consumers that know it; any other consumer treats the fragment as unresolved, as described below.

**For a concept, a fragment is an ordinary heading anchor.** No kind tag, so existing markdown renderers keep working and a link into a `.md` file behaves the way readers already expect.

```markdown
[NRR's caveats](/domains/revenue/metrics/net-retention.md#on-time)
```

**Consumers that don't understand fragments still work.** A consumer that doesn't recognize a fragment falls back to the whole file, since the file itself still resolves. A consumer that understands the target's type can go further: resolve the fragment and, when building a graph, treat `model.yaml#metric:a` and `model.yaml#metric:b` as distinct nodes rather than collapsing both onto the file. Ignoring fragments entirely is also fine.

**Why this is safe.** The spec already reads a link's target with the fragment removed, so a fragment a consumer does not understand leaves a working whole-file link. Standard markdown carries fragments through renderers already. Every existing link keeps working unchanged.

**Why fragments are needed.** Without fragments, referencing an individual metric would require giving every metric in a large model its own concept file.

### Links to concepts and whole files

**Another metric with its own concept is a link to that concept.**

```markdown
Unlike [ARR](/domains/revenue/metrics/arr.md), NRR is a ratio and has no
month-end value.
```

Bundle-absolute paths survive file moves. The link is untyped, so the surrounding prose carries the relationship, and consumers must accept broken links, so a link to a concept nobody has written yet is legal. Where the metric has no concept, link into the model with a fragment instead.

**The whole model file is still linkable** without a fragment, for when the model itself is the subject. The model file is an asset, and the spec allows links to assets, so a non-`.md` target is expected.

## What a stage one concept answers

**The model is the boundary.** Because a stage one concept declares no approved request list, the model itself defines what can be asked. Ossie specifies datasets, relationships, fields, and time markers, so an agent with the model and concept prose can request any metric and field combination the model supports. The request has the same shape as in stage two, just without an approved allowlist, which is enough for most metrics.

**Stage one cannot reject semantically invalid requests.** Any combination the model can join is a valid request, including ones that mislead, such as NRR by fiscal month, and ones that policy closes, such as anything by `employee.full_name`. Only the concept prose can warn against them, and only an agent that reads it will.

---

# Stage two: declaring a surface

**Stage two is purely additive.** A stage one concept gains `metric`, `dimensions`, and optionally `default_time_dimension`. The model link and its version stay as they are, and the prose keeps its job of explaining why the list is what it is.

## How the two stages compare

|  | Stage one | Stage two |
| :---- | :---- | :---- |
| Frontmatter | `semantic_model`, `semantic_model_version` | plus `metric`, `dimensions` |
| Claim | This is what the model means | These requests are approved |
| Agent asks for | A metric and fields | A metric and fields |
| Agent gets | The model, and works the set out from it | A written list, with refusal outside it |
| Bounded by | The model's own expressiveness | An authored list |
| A wrong request yields | A plausible wrong number | A refusal |
| Review unit | One model | One metric |
| Cost to author | One file | One file per metric |

A concept that declares a surface is called a **bounded** concept below.

**Mixing is the normal case.** A stage one concept carries the orientation, grain rules, and cross-cutting caveats. Bounded concepts cover the individual metrics worth approving and link back to the model concept for shared context.

**Which one governs is decided per metric.**

- A metric with a bounded concept is answered from that concept's surface, and a request outside it is refused even though the model would permit it.
- A metric without one is answered from the model.

Scope is exactly one metric. Declaring a surface for `net_revenue_retention` does not close `arr` or the rest of the model, so teams can adopt surfaces incrementally without restricting existing queries on other metrics.

**Surfaces rely on cooperating consumers, not access control.** A surface tells a consumer which requests to accept for a metric. It does not stop anyone with access to the model or the warehouse from running a different query; where that matters, enforcement belongs to the warehouse's own permissions.

Requests exist only at runtime when an agent queries a consumer; they are not stored in bundle files.

## The surface

A metric's **surface** is the set of requests it accepts, and it is exactly what the concept lists. A request means one concrete ask: this metric, grouped by these dimensions, under these filters, the period among them.

```yaml
metric: net_revenue_retention
dimensions: [account.segment, account.region, account.industry, product.family,
             employee.team, date_dim.fiscal_quarter, date_dim.fiscal_year]
default_time_dimension: date_dim.fiscal_quarter
```

| Key | Use | Meaning |
| :---- | :---- | :---- |
| `metric` | To declare a surface | The name of one metric defined in the linked model |
| `dimensions` | With `metric` | Every dimension this metric may be grouped by, filtered on, or ordered by, time dimensions included |
| `default_time_dimension` | Optional | Which time dimension applies when the asker names none; one of `dimensions` |

The list is **exhaustive**. Omitted dimensions are unavailable, so adding a new field to the model does not expose it on bounded metrics until someone adds it to the concept (failing closed by default).

### What the list covers

**`dimensions` governs grouping, filtering, and ordering alike.** Treating it as a grouping-only list would create a loophole: leave `employee.full_name` out of the list but accept it as a filter, and a caller can still obtain per-individual figures one request at a time.

**Time dimensions are ordinary dimensions.** `date_dim.fiscal_quarter` is listed alongside `account.segment` and obeys the same rule. Grouping by it returns a quarterly series, filtering on it picks a period, and ordering by it sorts chronologically. There is nothing else to declare, because Ossie has no grain or hierarchy concept: it marks a field's time role with `is_time` and never says that months roll up into quarters.

**Nothing relative appears in a concept**: concepts list static model fields. *Last quarter* becomes `FY26Q2` only once someone knows which quarter it is now.

**`default_time_dimension` prevents accidental cross-period aggregation when no time filter is given.** Omit a dimension and you get a coarser answer; omit time and you get every period summed together, which double-counts a point-in-time measure like ARR and produces nonsense for a ratio like NRR. A consumer identifies which dimensions are time dimensions by reading `is_time` from the model.

### One metric per bounded concept

Each metric with an approved surface gets its own file, and their surfaces differ:

```yaml
# metrics/net-retention.md
dimensions: [account.segment, …, date_dim.fiscal_quarter, date_dim.fiscal_year]

# metrics/arr.md
dimensions: [account.segment, …, date_dim.fiscal_month,
             date_dim.fiscal_quarter, date_dim.fiscal_year]
```

Month-end ARR is a valid point-in-time snapshot, so a monthly breakdown is meaningful. NRR is a cohort ratio tracked quarterly or annually; monthly slices are noisy, and averaging monthly percentages doesn't equal quarterly NRR. A single shared surface could not fit both. Because surfaces are allowlists, there is no separate deny mechanism: a grouping that should not be used is a grouping that is not listed.

**A surface is per-metric, so a bounded concept is per-metric**, for two reasons.

- **It is how OKF already works.** The spec defines `resource` as a URI for the underlying asset the concept describes, singular, and defines a concept ID as the file path minus `.md`.
- **Review and prose get a scope.** NRR's caveats and ARR's caveats are different, and `verified` applies to a whole file. One file covering both means one sign-off covering both, and a consumer assembling what an agent sees for NRR would serve ARR's warnings alongside it.

**The cost is duplication.** `semantic_model` and `semantic_model_version` repeat in every concept drawn from the same model, so a model edit means updating the hash in several files. This is mechanical, since the hash can be recomputed and rewritten by tooling. Prose shared by several metrics is the harder case, and a stage one concept over the model is its natural home.

### Recording the reasoning

A list says what is offered and cannot say why. A reader sees that NRR has no `date_dim.fiscal_month` and cannot tell whether that was deliberate or accidental, nor does the list warn when an allowed grouping is misleading. Concept prose should document:

- **Why an entry is missing**, so a refusal can be explained and the next author does not re-add it without realising.
- **Which available groupings still mislead**, where a request passes validation but produces a misleading number that mechanical checks cannot catch.

No new field is needed. A consumer serving the list should serve the prose with it.

### What the author is responsible for

This list is written and maintained by the concept author, not derived automatically from the model.

**Every entry must name something the model actually has.** A misspelled or deleted field is not caught when the concept is written. It fails when somebody asks for it.

**A dimension must be usable without fanning out.** Grouping by a field on the *many* side of a relationship multiplies rows: one account holding three subscriptions becomes three, and every account-level total triples. Because fan-out silently inflates totals without raising an error, authors must verify cardinality before publishing.

**A time dimension must be a field the model exposes**, so a model with no date dimension offers none and its metrics may be asked for only as totals.

**A known limitation: `dataset.field` names a destination, not the path that reaches it.** Where a model reaches the same dataset more than one way, a date dimension joined on both sold date and renewal date, `date_dim.fiscal_quarter` is ambiguous. Ossie 0.1.1 has no way to name which relationship a field is reached through.

Inside a bounded concept, a bare `account.segment` in prose joins into the concept's own `dimensions` list, the way footnote labels join into `sources[].id`. A fragment remains the better choice where correctness matters, since a validator can resolve it.

## What a request looks like

**OKF does not define one.** A concept only declares what a metric accepts; consumers translate user questions into requests and queries. The example below is illustrative.

```yaml
metric: net_revenue_retention
dimensions: [account.segment, date_dim.fiscal_quarter]
filters:
  - { dimension: account.region, op: in, values: [EMEA] }
  - { dimension: date_dim.fiscal_quarter, op: in, values: [FY26Q1, FY26Q2] }
order_by: { by: date_dim.fiscal_quarter, direction: asc }
```

One metric per request, because a request is for one number. Every entry under `dimensions` and every `dimension` under `filters` comes from that single allowlist.

**Stage one makes the same request**, in the same shape and the same names. The difference is what it is checked against: a bounded concept's list, or the model itself. In neither case does the agent compose SQL, invent a column, or add a join. Attested Computation draws the same boundary when it lets an agent supply parameter values but not edit the computation.

Leaving the request vocabulary undefined is deliberate. It is the part of this area that changes fastest, and the part Ossie's roadmap already claims.

## Field summary

**Stage one.**

| Field | Use | Kind |
| :---- | :---- | :---- |
| `semantic_model` | To be model-backed | Path |
| `semantic_model_version` | With `semantic_model` | Content hash |

Plus one convention: **a `#` fragment on a link target names an entity inside the target file.**

**Stage two.**

| Field | Use | Kind |
| :---- | :---- | :---- |
| `metric` | To declare a surface | Name of one metric in the model |
| `dimensions` | With `metric` | List of dimension references, time dimensions included |
| `default_time_dimension` | Optional | One entry from `dimensions` |

All five frontmatter keys are optional, so existing concepts that omit them continue to work without changes.

---

# E2E Example

Both stages end to end, so the stage one file can be read on its own and the stage two files show what approving a metric adds to it. The model is core Ossie `0.1.1` with no `custom_extensions`.

### 1. The model

A few field objects are shown in full so the real shape is visible; the rest are named in comments. The `dimension` attribute carries only `is_time`; Ossie's reference models include it by convention to mark grouping fields, though the schema does not enforce this. `is_time` marks a field as a time dimension, not a granularity, so each fiscal field below sets it explicitly.

```yaml
version: "0.1.1"                                # the schema pins this exact string

semantic_model:
  - name: revenue
    description: Subscription revenue and retention

    datasets:
      - name: subscription                      # the fact table
        source: analytics.finance.subscription
        primary_key: [subscription_id, period_date_sk]
        fields:
          - name: arr_amount                    # no dimension block: aggregated
            expression: { dialects: [ { dialect: ANSI_SQL, expression: arr_amount } ] }
          # arr_amount_prior:                   same shape
          # in_start_cohort:                    same shape; true when the account held ARR at period start
          # subscription_id, account_id, product_id, period_date_sk: keys, dimension: { is_time: false }

      - name: account
        source: analytics.crm.account
        primary_key: [account_id]
        fields:
          - name: segment
            expression: { dialects: [ { dialect: ANSI_SQL, expression: segment } ] }
            dimension: {}
          # region, industry:                   same shape
          # owner_employee_id:                  key

      - name: date_dim
        source: analytics.common.date_dim
        primary_key: [date_sk]
        fields:
          - name: fiscal_quarter
            expression: { dialects: [ { dialect: ANSI_SQL, expression: fiscal_quarter } ] }
            dimension: { is_time: true }
          # fiscal_month, fiscal_year:          same shape, also is_time: true
          # date_sk:                            key

      - name: employee
        source: analytics.hr.employee
        primary_key: [employee_id]
        # fields: employee_id (key), team, full_name

      - name: product
        source: analytics.catalog.product
        primary_key: [product_id]
        # fields: product_id (key), family

    relationships:                              # from = many side, to = one side
      - { name: subscription_to_account, from: subscription, to: account,  from_columns: [account_id],        to_columns: [account_id] }
      - { name: subscription_to_product, from: subscription, to: product,  from_columns: [product_id],        to_columns: [product_id] }
      - { name: subscription_to_date,    from: subscription, to: date_dim, from_columns: [period_date_sk],    to_columns: [date_sk] }
      - { name: account_to_owner,        from: account,      to: employee, from_columns: [owner_employee_id], to_columns: [employee_id] }

    metrics:
      - name: net_revenue_retention
        expression:
          dialects:
            - dialect: ANSI_SQL
              expression: >-
                SUM(CASE WHEN subscription.in_start_cohort THEN subscription.arr_amount END)
                / NULLIF(SUM(subscription.arr_amount_prior), 0)
        description: Current ARR of the accounts active at the start of the period, relative to their prior ARR
        ai_context:
          synonyms: ["NRR", "net dollar retention"]

      - name: arr
        expression:
          dialects: [ { dialect: ANSI_SQL, expression: SUM(subscription.arr_amount) } ]
        description: Annual recurring revenue

      # gross_revenue_retention:                same shape, excludes expansion
```

### 2. The concepts

```text
domains/revenue/
  revenue-model.md              stage one: model link only
  metrics/net-retention.md      stage two: metric: net_revenue_retention
  metrics/arr.md                stage two: metric: arr
  models/revenue.ossie.yaml     the model
```

**`revenue-model.md`**, the stage one concept. It stands on its own: the model is answerable from it before either metric file below exists.

```markdown
---
type: Semantic Model
title: Revenue model
description: Orientation for the subscription revenue semantic model.
semantic_model: /domains/revenue/models/revenue.ossie.yaml
semantic_model_version: sha256:9f3c1a…
status: stable
verified: { by: human:ahormati, at: 2026-07-08T09:00:00Z }
---

One row per subscription snapshot. Accounts may hold several, so a grouping on
[`product.family`](/domains/revenue/models/revenue.ossie.yaml#field:product.family) splits an
account across products and per-product figures do not reconstruct the
account's own.

**Cohorts.** Retention is measured on the account cohort active at the start
of the period. Cohort construction changed in FY26Q1: accounts acquired
through the Meridian acquisition were previously excluded and are now
included from their contract start date. Figures either side of that boundary
are not like-for-like, and this applies to every metric in the model.

**Closed fields.**
[`employee.full_name`](/domains/revenue/models/revenue.ossie.yaml#field:employee.full_name)
exists in the model and is closed to reporting under privacy policy PRV-4. Use
[`employee.team`](/domains/revenue/models/revenue.ossie.yaml#field:employee.team).

**Metrics.** The two with approved surfaces are
[`net_revenue_retention`](metrics/net-retention.md) and
[`arr`](metrics/arr.md). Others in the model, including
[`gross_revenue_retention`](/domains/revenue/models/revenue.ossie.yaml#metric:gross_revenue_retention),
have no surface, so a request for one is checked against the model and the
caveats above are the only thing narrowing it.
```

`gross_revenue_retention` can be linked, explained in a sentence, and queried against the model without needing its own concept file.

**`metrics/net-retention.md`**, stage two. The `semantic_model` keys are the stage one pair unchanged; the surface is added below them.

```markdown
---
type: Metric
title: Net revenue retention
description: Expansion-inclusive retention for the subscription business.
semantic_model: /domains/revenue/models/revenue.ossie.yaml
semantic_model_version: sha256:9f3c1a…
metric: net_revenue_retention
dimensions: [account.segment, account.region, account.industry, product.family,
             employee.team, date_dim.fiscal_quarter, date_dim.fiscal_year]
default_time_dimension: date_dim.fiscal_quarter
status: stable
verified: { by: human:ahormati, at: 2026-07-08T09:00:00Z }
sources:
  - id: retention-standard
    resource: /domains/revenue/policies/retention-standard.md
    title: Retention reporting standard
---

Retention is measured on the account cohort active at the start of the
period, per the retention reporting standard.[^retention-standard] Cohort
construction, including the FY26Q1 Meridian boundary, is described in the
[revenue model](/domains/revenue/revenue-model.md).

## On time

This metric offers `date_dim.fiscal_quarter` and
`date_dim.fiscal_year`, and deliberately not `date_dim.fiscal_month`: it is a
ratio and cannot be averaged across months, and contracts renew annually, so
monthly movement reflects renewal timing rather than performance.
[ARR](/domains/revenue/metrics/arr.md) offers valid month-end snapshots.

## On owner-level groupings

`employee.team` is offered and
`employee.full_name` is not; individual attribution is closed under privacy
policy PRV-4.

## On grouping by product family

It is available, and it usually misleads.
Retention is an account-level measure and accounts commonly hold several
products, so per-product figures do not reconstruct the account's retention.
Prefer `account.segment` unless product-level attribution is what was asked
for. The same grouping on ARR is sound.

[^retention-standard]: Retention reporting standard
```

**`metrics/arr.md`**, frontmatter only (adding monthly granularity to the surface).

```yaml
type: Metric
title: ARR
description: Annual recurring revenue for the subscription business.
semantic_model: /domains/revenue/models/revenue.ossie.yaml
semantic_model_version: sha256:9f3c1a…
metric: arr
dimensions: [account.segment, account.region, account.industry, product.family,
             employee.team, date_dim.fiscal_month, date_dim.fiscal_quarter,
             date_dim.fiscal_year]
default_time_dimension: date_dim.fiscal_quarter
```

### 3. What the agent sees

Stage two produces the menu below. With stage one alone, an agent gets `revenue-model.md`'s prose and the model itself, and works out an equivalent list for itself from the model's fields and relationships, with nothing marking which entries anyone approved.

```text
net_revenue_retention
  dimensions  account.segment, account.region, account.industry,
              product.family, employee.team,
              date_dim.fiscal_quarter (time, default), date_dim.fiscal_year (time)

arr
  dimensions  account.segment, account.region, account.industry,
              product.family, employee.team,
              date_dim.fiscal_month (time), date_dim.fiscal_quarter (time, default),
              date_dim.fiscal_year (time)

current     date_dim.fiscal_month   = FY26M09
            date_dim.fiscal_quarter = FY26Q3
            date_dim.fiscal_year    = FY26
```

**The menu spans concepts.** Each metric's list comes from its own file, and the consumer assembles them. The `default` marker comes from the concept too. The **`time` marker does not**: the consumer reads `is_time` from the model.

**`gross_revenue_retention` is absent from the menu**, so it remains unbounded and an agent queries it using the model directly.

**`current` comes from the consumer's own clock**, which is why it is not a bundle field: it would be out of date within a quarter. It is there so the agent can work out *last quarter* without a calendar of its own.

Each concept's body is served with its own metric, so the reason `fiscal_month` is unavailable for NRR reaches an agent working on NRR and not one working on ARR.

### 4. Requests accepted and rejected

| Request | Result |
| :---- | :---- |
| NRR by `account.segment`, fiscal quarter, EMEA | **Accepted** |
| NRR by `employee.full_name` | **Rejected**: not declared; the body cites privacy policy PRV-4 |
| NRR filtered to one `employee.full_name` | **Rejected**: filters are checked against the surface too |
| NRR by `date_dim.fiscal_month` | **Rejected**: not in NRR's `dimensions` |
| **ARR** by `date_dim.fiscal_month` | **Accepted**: month-end ARR is a valid snapshot, so month is listed |
| NRR by `product.family` | **Accepted**: declared, though the body warns it misleads |
| "What's our NRR?" | **Accepted** at `default_time_dimension`, stated in the answer |
| **GRR** by `employee.full_name` | **Accepted**: no surface bounds GRR, so the model governs |

The **month rows show why each metric needs its own surface**: the same field on the same fact table is right for one metric and wrong for the other. The **`employee.full_name` rejection** comes from omitting the field, while the concept prose explains why. The **filter rejection** is the one most easily missed. And the **`product.family` request is accepted**: the request is valid in the schema even though it usually misleads, which only prose can warn about.

**The last row shows the tradeoff of leaving a metric unbounded.** The privacy caveat in `revenue-model.md` covers GRR too, but with no surface nothing turns it into a rejection. An agent has to read the prose and decline on its own.

Prose still carries context that neither the surface nor the model can express, such as the FY26Q1 cohort change, which would otherwise make valid numbers misleading across periods.
