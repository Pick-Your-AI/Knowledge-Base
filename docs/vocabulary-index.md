# Vocabulary index

The [structured index](../vocab/Knowledge-Base.yaml) lists the Knowledge-Base files that carry vocabulary and points to the repositories that define the product terms. Start with the [Knowledge Hub glossary](../_MeMyselfandI/glossary.md) for plain-language explanations.

| Looking for | Source |
| --- | --- |
| Shared concept IDs, labels, definitions and status | [Concept dictionary](../dictionary/terms.json), [upper classes](../dictionary/upper.json) and [dictionary rules](../dictionary/README.md). Check each concept's status before relying on a frozen definition. |
| Vocabulary hand-back fields and accepted status values | [Hand-back template](../vocab/_template.yaml) and [dictionary checker](../scripts/check_dictionary.py). |
| Builder component kinds, build and selection fields, compatibility results, prices and estimates | [Research contract v1](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/01608126652bd67bafd61763039a2e2d9ffaf8e1/contracts/v1/README.md) and its schemas. The [contract and API page](../_MeMyselfandI/product/api-and-contract.md) gives an overview. |
| Catalog evidence, verification and publication | [Knowledge Hub evidence rules](../_MeMyselfandI/catalog/evidence-rules.md) point to the policies. [Research evidence guidance](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/main/research/T0-configuration/catalog-data-sources.md) explains evidence grades. The [v1 common schema](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/01608126652bd67bafd61763039a2e2d9ffaf8e1/contracts/v1/schemas/common.schema.json) defines `verification_status`. |
| Pipeline record types, ingestion stages and review states | [Catalog Pipeline draft schemas](https://github.com/Pick-Your-AI/pick-your-ai-catalog-pipeline/blob/main/schemas/README.md) and the [pipeline overview](../_MeMyselfandI/product/catalog-pipeline.md). |
| Database tables, migrations and planned entities | The [database page](../_MeMyselfandI/product/schema.md) gives design context. The [reference tables](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/01608126652bd67bafd61763039a2e2d9ffaf8e1/contracts/v1/sql/postgres_reference.sql) live in Research. [Database design and migrations](https://github.com/Pick-Your-AI/pick-your-ai-schema/blob/main/README.md) are in the Schema repo's scope. |
| Directory taxonomies, records and release states | The [catalog overview](../_MeMyselfandI/catalog/README.md) links to the Applications, Datasets and Papers pages. Those pages point to each repository's contract or research policy. |

The packaged glossaries under `documents/glossaries/` are dated copies. Use the upstream source named in each copy for its maintained definitions. See [how the copies are built](../documents/build/README.md).
