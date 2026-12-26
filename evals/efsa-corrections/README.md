# Test cases for the remaining EFSA corrections

34 synthetic coding cases for nine corrections from
[#90](https://github.com/Chili36/Foodex2_Wiki/issues/90) and
[#91](https://github.com/Chili36/Foodex2_Wiki/issues/91). Each correction has
at least one `positive` case, where the rule applies, and one `negative` case,
where a similar food must not get it. All start with `reviewed: false`.

Give the coder only `input`, `reporting_domain` and `target_hierarchy`.
Compare the base term and all explicit facets with `expected_code`, in any
order. `also_accepted` holds codes that EFSA's text also allows. Facets in
`forbidden_facets` are the mistakes each case looks for.

Every code passes the FoodEx2 Code Validator with MTX 17.2 in the listed
hierarchy. That shows the code is allowed, not that it is the right one.

Four negative cases rest on a wiki interpretation, not on EFSA text:
LIGHT-N2, LIGHT-N3, WILD-N1 and PACK-N2. Their `rationale` says so.
