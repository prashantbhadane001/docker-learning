# Compose Errors

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/09.md)

### Read the health checks

Interval controls the time between probes. Timeout limits one probe. Retries counts consecutive failures before Docker marks a running container unhealthy. A start period gives the application time to initialize. A simple list under depends_on controls startup order. The service_healthy condition adds a readiness requirement.

**Exercise** • Stop Redis while the two-service API runs. Which URL still responds normally? The root endpoint. Health checks influence initial startup and status. An API still needs to handle a later outage.
