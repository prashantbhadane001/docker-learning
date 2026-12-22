# 10.11 · Development vs production

> Outline plus related reading. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Deployment checklist for a Linux VM

- **Network** • Point the domain to the intended server. Configure HTTPS at the proxy. Allow only required inbound traffic and restrict administrative access. Verify that database and cache ports are internal.
- **Storage** • Protect credentials and database backups separately. Decide which uploads and vector data must survive host loss. Document retention and practice a restore.
- **Availability** • Use readiness checks, graceful shutdown and bounded timeouts. Choose a restart policy for unexpected exits. A health check alone does not restart the process.
- **Observability** • Rotate logs. Capture error rate, latency percentiles, CPU, RAM, disk, queue length and connection pool usage. Prometheus can collect metrics and Grafana can visualize them.
- **Release strategy** • A simple replacement may briefly interrupt requests. A blue-green deployment starts a second environment and switches traffic after verification. A rolling deployment replaces replicas gradually when the infrastructure supports it.

**Full saved reading** · [Lesson 18 · Deploy and roll back](../../references/saved-course/lessons/18.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-10-multiple-compose-files/README.md) · [Next lesson](../lesson-12-fastapi-postgresql-redis-project/README.md)
