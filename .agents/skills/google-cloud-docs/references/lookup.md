# Lookup details

## Discover the tools

Use the MCP client's tool discovery to inspect the input schema. Google's Developer Knowledge server offers `search_documents`, which accepts a string named `query`. Use a focused query with the service and the behavior to verify.

A search result may include a document identifier and an excerpt. When the identifier has the form `documents/docs.cloud.google.com/...`, use the corresponding official HTTPS page as the source. Check that the content supports the claim before citing it.

## Handle an unsuccessful lookup

- An empty result means the search found no evidence. Try a more specific query or open the relevant official Google documentation through an available read-only tool.
- A rate limit means the search could not run. Use another trusted source if available. If retrying, respect any wait time provided by the server.
- If no reliable source confirms the answer, tell the user it could not be verified.

## Example

For the Cloud Run service port, verify the default and how to override it in the official container contract. [Cloud Run container contract](https://docs.cloud.google.com/run/docs/container-contract)
