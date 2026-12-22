# Deployment Errors

[Read the original saved chapter for context and prerequisites](../references/saved-course/lessons/18.md)

# Lesson 18 · Deploy and roll back

**Extension lab** • A functioning local stack still needs a release plan. Record which environment receives the deployment, what success looks like and which image can restore the last healthy version.


A Linux VM with Compose is a useful starting point for one host. Keep PostgreSQL and Redis internal. A reverse proxy on the host can accept HTTPS and forward requests to the API on loopback. In a containerized proxy, use the API service name on a shared network.

1. Record the previous known-good image digest and database schema. Take a database backup and restore it to an isolated database before relying on it.
2. Prepare a separate production Compose file. Replace the API build setting with the approved registry image pinned by digest. Provide runtime secrets, restart policy, log rotation and measured resource limits.
3. Validate the configuration. Pull the candidate. Check migration compatibility before replacing the API.
4. Check readiness and send a synthetic request. Compare errors, latency, memory and database connections with the previous release.
5. If checks fail, restore the previous digest and recreate the API only when the schema remains compatible. Otherwise use the tested migration recovery plan.



### Rehearse locally with a separate project

Run from the lab directory with .env already configured and port 8099 free. The new project name gives the rehearsal its own volume.

```powershell
$env:APP_PORT = '8099'
docker compose -p chat-rehearsal up --build -d
docker compose -p chat-rehearsal ps -a
docker compose -p chat-rehearsal logs --tail=30 api
```

Once ready, request `http://127.0.0.1:8099/messages`. Use `docker compose -p chat-rehearsal down` and `Remove-Item Env:APP_PORT` when finished. The rehearsal volume remains available. Consider orchestration when you need to schedule across hosts, recover from host failure or coordinate rolling updates.




### Deployment checklist for a Linux VM

- **Network** • Point the domain to the intended server. Configure HTTPS at the proxy. Allow only required inbound traffic and restrict administrative access. Verify that database and cache ports are internal.
- **Storage** • Protect credentials and database backups separately. Decide which uploads and vector data must survive host loss. Document retention and practice a restore.
- **Availability** • Use readiness checks, graceful shutdown and bounded timeouts. Choose a restart policy for unexpected exits. A health check alone does not restart the process.
- **Observability** • Rotate logs. Capture error rate, latency percentiles, CPU, RAM, disk, queue length and connection pool usage. Prometheus can collect metrics and Grafana can visualize them.
- **Release strategy** • A simple replacement may briefly interrupt requests. A blue-green deployment starts a second environment and switches traffic after verification. A rolling deployment replaces replicas gradually when the infrastructure supports it.



### Practice a rollback decision

Suppose version B doubles response latency but still returns HTTP 200. Compare identical requests, look for slow dependency calls and check the accepted latency goal. When that goal is breached, revert to the recorded image if schema compatibility permits. Verify both new writes and existing reads. Document the release ID and result.

**When to consider Kubernetes** • A workload spread across hosts may need coordinated scheduling, rolling updates and recovery after a node fails. Start by identifying those requirements. A Compose file remains useful for local development even if production uses an orchestrator.
