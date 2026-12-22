# 10.3 · Health checks

> Outline plus related reading. This page is an index and study aid. The linked chapter preserves its own numbering.

## Related excerpt from the saved course

### Read the health checks

Interval controls the time between probes. Timeout limits one probe. Retries counts consecutive failures before Docker marks a running container unhealthy. A start period gives the application time to initialize. A simple list under depends_on controls startup order. The service_healthy condition adds a readiness requirement.

**Exercise** • Stop Redis while the two-service API runs. Which URL still responds normally? The root endpoint. Health checks influence initial startup and status. An API still needs to handle a later outage.

**Full saved reading** · [Lesson 09 · Read Compose one service at a time](../../references/saved-course/lessons/09.md)

[Practical and source links](practical/README.md) · [Phase](../README.md) · [Course](../../README.md)

[Previous lesson](../lesson-02-depends-on-and-startup-order/README.md) · [Next lesson](../lesson-04-restart-policies/README.md)
