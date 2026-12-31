# Turn a customer fix into a reusable component

1. Write down two independently observed needs. For example, both the support
   desk and the manufacturing lookup must defer on missing evidence.
2. Keep the shared contract small. Return the approved text, its source and
   an explicit review decision. Region and machine revision stay in the adapters.
3. Use synthetic fixtures and obtain permission before sharing implementation
   material. Remove customer endpoints, secrets and proprietary rules.
4. Ask a second engineer to implement a third adapter. Record changes required,
   hours saved, failed assumptions and who owns compatibility.
5. Publish a versioned contract only after review. Keep a local fix if the
   second use would require unrelated policy changes.

A useful release test passes the wrong revision and an unknown region.
Both must defer without exposing another record. Include that test with
the [field report](submit-product-feedback.md).
