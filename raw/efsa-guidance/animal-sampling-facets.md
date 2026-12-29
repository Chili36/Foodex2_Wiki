---
title: "Animal Sampling Facets"
select_when: >-
  The sample is an animal, vector or environmental matrix taken for animal
  health or zoonoses reporting, and the case must describe the sampled part,
  a mix of organs or tissues, the host a vector was collected from, or the
  animal's age class.
source_tier: "mixed"
sources:
  - "EFSA Supporting Publications - 2021 -  - FoodEx2 maintenance 2020.pdf"
  - "EFSA Supporting Publications - 2022 -  - FoodEx2 maintenance 2021.pdf"
  - "EFSA Supporting Publications - 2024 -  - FoodEx2 maintenance 2023.pdf"
  - "EFSA Supporting Publications - 2025 -  - FoodEx2 maintenance 2024.pdf"
  - "EFSA Supporting Publications - 2026 -  - FoodEx2 maintenance 2025.pdf"
  - "EFSA Supporting Publications - 2019 -  - FoodEx2 maintenance 2016‐2018.pdf"
related:
  - "[[facet-coding-rules]]"
  - "[[production-method-facets]]"
  - "[[vmpr-foodex2]]"
last_updated: "2026-12-29"
---

# Animal Sampling Facets

## Sampled Part, Host And Age Class

<!-- rule: FAC-013 m2020:7,16+m2021:7-8 sampling change -->
- Environmental dust `F02.A0C71` describes the sample part. Choose the appropriate base for the domain. `A0C60` concerns non-food animal matrices and lost its implicit `F02` in 2021. (2020 maintenance p7, p16, 2021 maintenance p7-8)
<!-- rule: FAC-014 m2023:9,16 sampling guidance topic=F34 -->
- For a sampled vector, record the host it was attached to when collected using one `F34`. For example, a tick collected on cattle can take `F34.A057E` for cattle. The vector species alone cannot identify its host. (2023 maintenance p9, p16, MTX 17.2)
<!-- rule: FAC-016 m2020:10+m2024:18+m2025:15+m2016-2018:18 sigma constraint topic=F31 -->
- Only SIGMA uses the `F31` general age classes `A18GB`, `A18GC`, `A18GD` and `A18GE` under non-reportable `A18GA`. Keep post-mortem classes under `A18FT` separate from ages and bird-specific sampling stages. Multiple `F31` values must be consistent. (2020 maintenance p10, 2024 maintenance p18, 2025 maintenance p15, MTX 17.2 F31)
<!-- rule: FAC-018 m2025:13 sampling change -->
- `F02.A1B1E Multiple organs/tissues (as part-nature)` describes a mixture of more than one organ or tissue from the same animal, introduced for avian-influenza sampling. Distinguish it from `A16XT Organ/tissue (zoonoses)` and do not infer a pool of multiple animals. The chosen base and reporting-domain rules still apply. (2025 maintenance p13)

## Relevant Policy

- [[policy-contract]] `C08`: add only facets that contribute information not already implicit in the base term.

## Relevant Business Rules

- `BR25`: `F02` and `F34` take a single value. See [[business-rules]].
