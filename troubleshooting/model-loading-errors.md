# Model Loading Errors

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/16.md)

### From a training job to a loaded service

```mermaid
flowchart TD
    A[Training container] --> B[Versioned model artifact]
    B --> C[Validation job]
    C --> D[Inference container]
    D --> E[Readiness check]
    E --> F[Prediction request]
```

Choose an image-bundled model when a small fixed model must travel with the app. Use an external model store or read-only mount for larger weights that change independently. A named model cache avoids repeated downloads on the same machine. A cache can be evicted, so retain the source revision and checksum independently.

**Compare three workloads**

- Batch scoring starts a process, reads a dataset, writes output and exits. Success can be exit 0 with a verified output row count.
- An embedding API loads a model at startup and waits for requests. Measure first-request latency separately from warm throughput.
- A document worker takes queued tasks and retries transient failures. Make each task safe to repeat by using a stable document identifier.

**Exercise** • Run the demo model with 0.8 and 0.9. Predict which result changes. Verify that a writer cannot modify the read-only inference mount. To remove only the practice parameter volume after finishing, use `docker volume rm d16-model`.

**GPU troubleshooting** • First confirm the GPU on the host, then in a validation container, then inside the framework. If the framework reports no device despite successful validation, check the installed package variant. For a local LLM server such as Ollama or vLLM, benchmark the same model revision, precision, context size and concurrent request count before comparing timings.
